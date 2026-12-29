# RBG_SSM_4K 0.5.0 — starbase template editor

## Contents

- [Starting 0.5.0](#starting-050)
- [Editor and construction](#editor-and-construction)
- [Checking 0.5.0](#checking-050)
- [History through 0.4.0](#history-through-040)
- [Stations 0.4.0](#stations-040)
- [Stations 0.3.6](#stations-036)
- [Station test 0.3.2](#station-test-032)
- [Version 0.3.0](#version-030)
- [Trial 0.2.5](#trial-025)
- [Trial 0.2.4](#trial-024)
- [Trial 0.2.3](#trial-023)
- [Trial 0.2.2](#trial-022)
- [Load order](#load-order)
- [Opening the editor](#opening-the-editor)
- [Selecting defenses](#selecting-defenses)
- [Order price and duration](#order-price-and-duration)
- [In-game checks](#in-game-checks)
- [Purchase and completion](#purchase-and-completion)
- [Reading the labels](#reading-the-labels)
- [Build results](#build-results)

[Русский](README_RU.md) · [Port specification](TZ_PORT_EN.md) · [Changes](CHANGELOG_EN.md) · [Vanilla impact](VANILLA_CHANGES_EN.md)

## Starting 0.5.0

[SSM 4K](../../RBG_SSM_4K/mod/descriptor.mod) for Stellaris `v4.6.*` includes the full redesign from `RBG_SSM_4K_REF` version `0.0.43`. The distribution uses the `rbg_ssm_4k` namespace and the `rbg_ssm_4k_` prefix.

1. Enable `Expanded Starbase Slots 4K` and `RBG_SSM_4K`. Leave `RBG_SSM_4K_REF` disabled. Both builds define the station window.
2. Fully restart Stellaris. For testing, load a save from before either SSM 4K build was first enabled in that campaign. If you have no such save, start a new campaign. Version `0.5.0` does not migrate templates, prices, designs or orders saved in `0.4.0` or REF.
3. Click Templates in the station window. Each of the three station families has ten independent templates.

## Editor and construction

On starbases and orbital rings the buttons appear in the Modules header. On deep space citadels they appear in the Buildings header. Refresh recalculates ten templates at that station. Templates also opens the last slot selected for that family. Outposts allow planning.

Click a module to increase its target or a building to toggle it. Row arrows move groups. Minus at one and the cross remove a group from the template. Preview shows the target, installed count, outstanding work and reasons for skipped or blocked items. The status tooltip lists skipped equipment even when an error takes priority. When changing slots, save, discard or stay. Cancel closes the editor without committing.

The Defense tab lists defense platforms and ion cannons separately. The catalog and composition use the same white icons as the native design list. The catalog holds up to 30 designs in total. Repeated clicks increase the target in a single row. Replace lets you select an active design of the same type for every template using the obsolete revision. Saving commits the replacement. Each template keeps its own quantity.

In Defense, select Edit price from the catalog or composition. In the design tooltip, find the Base lines under Components and Sections. The sections belong to the platform or cannon itself. For each resource add the base amounts for one unit and round the result up. Discounts apply automatically. The window starts on alloys. The 0 button clears one resource. Back, the close button and Esc return to the same template. Save records prices for all templates using the same revision. Cancel discards the edits. Ten zeros mean no price is set. You can still save the template.

Totals include only outstanding units. Hover over the Defense totals to see the combined quote, occupied slots, station cap, free slots and additional slots needed. A platform takes one slot and an ion cannon takes eight. The editor warns when there is insufficient space or the game reports different usage. You can still save the template.

Enable Show in construction menu and save the template. Open Defense → Defense Designs. Only checked slots for that station family appear. Hover over a template for outstanding quantities, price and time or a reason for unavailability. If the quote is stale, click Refresh at that station. Click an available template to queue it and pay its cost. An order requires one free defense slot. Cancel it in the station queue. Changes to the template and shared prices are locked during construction.

Check module and building rows before purchase. Installation starts at the number of occupied slots plus one. A gap can cause installed equipment to be replaced. Changes to the station or a design after payment can interrupt delivery. Full refunds and rollback of partial installations are not guaranteed in that case.

Templates use a white station silhouette with three arms. The game dims the icon for unavailable projects. Both ship class sheets use Proper 4K UI dimensions.

Opening, refreshing and saving recalculate the ten templates for the station family, including hidden ones. Until saved, draft edits appear only in the editor.

## Checking 0.5.0

1. Open the editor on a regular starbase. Add shipyards and a Fleet Academy. On the Defense tab choose a design, enter its price and check the totals on both tabs.
2. Save the template with visibility enabled in the construction menu. Compare the tooltip with the combined quote. Queue the order, cancel it and verify the refund and editing access.
3. Repeat the order and wait for completion. Check contents, installation order and defense counts. Refresh two stations while one is building. Confirm that the paid quote remains unchanged.
4. Save the game under a new name and reload that save. Keep the original for repeat tests. Check the templates, prices and `error.log`. Repeat on an orbital ring and a deep space citadel.

## History through 0.4.0

The following material describes previous releases. Build, activation and test instructions apply only to the versions indicated.

[0.0.18 specification](TZ_WINDOW_EN.md) · [0.0.17 specification](TZ_CLOSED_PANEL_EN.md) · [0.0.16 specification](TZ_CAPACITY_EN.md) · [0.0.15 specification](TZ_GROUP_ROWS_EN.md) · [0.0.13 specification](../RBG_SSM/TZ_CATALOG_EN.md) · [Research](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#link-to-the-template) · [Changes](CHANGELOG_EN.md) · [Vanilla objects](VANILLA_CHANGES_EN.md) · [0.0.24 specification](TZ_AUTO_DESIGNS_EN.md) · [0.1.1 specification](TZ_ALL_SLOTS_EN.md) · [0.1.2 specification](TZ_DEFENSE_EDITOR_EN.md) · [0.1.4 specification](TZ_DEFENSE_LAYOUT_EN.md#corrections-in-014) · [0.1.5 specification](TZ_DEFENSE_QUOTE_EN.md)

## Stations 0.4.0

The main single-player release with ESS 4K, RB_ST support and reserves is in `RBG_SSM_4K/mod/`. [Specification](TZ_OPTIMIZATION_EN.md) · [Build and checks](../../Instruments/RBG_SSM/README_EN.md#stations-040).

**Before ordering**, open the editor on each station and click Recalculate. This includes neighbouring orbital rings or deep space citadels in the same system. The tooltip groups equipment in catalogue order. Installation follows template order. Completed or skipped targets stay visible with zero left to build.

Starbases, rings and deep space citadels each have ten independent templates numbered 01–10. While any order for that type and number is queued, you can view the template and order it on another station. Editing resumes after the last order finishes or is cancelled. The lock in the native price represents one reserved unit. Both builds without reserves leave editing unlocked.

To test, order 10 at two deep space citadels in one system. Cancel the first, save and reload. Verify that 10 remains locked, 09 and slot 10 on rings and starbases remain editable, and the second completion sends a notification and unlocks the template. Repeat with the first order finishing and the second cancelled. Check contents, prices, times and installation order on all three types.

## Stations 0.3.6

**Check after restarting Stellaris.** Open and close the template editor on a starbase, an orbital ring and a deep space citadel. Check that the ring heading shows the planet name and that no new `Trying to remove undefined event target: rbg_ssm_4k_planet` entry appears in `logs/error.log`.

**Before each order**, open **Templates** on the selected starbase, orbital ring or deep space citadel, select the template number and click **Recalculate**. Repeat this on each station, even within the same system. [How to place an order](#purchase-and-completion).

Single-player 4K trial with ESS 4K, reserves and RB_ST support. Path `TMP/RBG_SSM/4k/stations_036/mod/`. [Specification](TZ_RING_CITADEL_EN.md) · [Catalogue](CATALOG_RING_CITADEL_EN.md) · [Build](../../Instruments/RBG_SSM/README_EN.md#stations-036).

Regular starbases, rings and deep space citadels each have templates 01–10. Find Templates next to modules on rings and buildings on deep space citadels. Editing 01 and 02 stays locked until the last order for that type and number finishes or is cancelled. Another station can still order the same template. Rings I and II keep the ion cannon target and skip it when ordering. Ring III and all deep space citadels require the technology, an available design and free capacity.

**Orbital ring.** You can save [ten buildings](TZ_RING_CONFLICTS_EN.md) despite local restrictions. On Equipment a skipped row retains its target, shows zero to build and gives the reason on the right. Recalculate checks the current ring, planet and system again. Open the same slot on another ring to see which buildings it can add. Only eligible work enters the order.

At Avangard in a copy of `GAME.sav`, add the orbital stock exchange, orbital embassy complex, orbital shield generator and transit hub. Save and reopen the template. Verify four targets, three planetary skips, one system skip and zero totals. Add one eligible platform and compare the price and duration with an SSM template containing just that platform. Only the platform should appear upon completion.

**First run.** Restart Stellaris and load a copy of `GAME.sav` dated 2210.04.07. It has no previous SSM records. Migration of old templates is unsupported. `TEST-2` contains three test ships left by the 0.3.2 probe.

1. While paused, open the regular starbase in Deneb, the ring at Avangard and all three deep space citadels. Check the title, scrolling, available items and counters. Ten beastports on the ring exclude an orbital shipyard. On a deep space citadel the Modules list on the left stays empty. Under Buildings on the right, select Crew Quarters, scroll to the end, then select and clear the last available checkbox. Save and reopen the template. The installed Crew Quarters should stay selected with zero units due.
2. Each deep space citadel has seven occupied building slots and no completed defenses. Set a target of one specific platform in deep space citadel template 01, enable visibility and save. Order it on one citadel in Defenses. Verify the charge, that station's queue, the selected platform and one SSM notification. Neighbouring stations should remain unchanged.
3. Raise the target to two and order 01 on two citadels. Cancel one, save and reload. Check the refund, the deep space citadel lock until the second order finishes and the independence of ring and regular starbase 01.
4. The ring has 120 occupied module slots and 14 occupied building slots. For defense, target one more than the existing count if capacity permits. Test equipment in free slots on a save copy. Compare influence, price, duration, installations and `on_finished` effects against the [test plan](TZ_RING_CITADEL_EN.md#verification-and-acceptance).

The model checks commands and conditions. Rendering, queue processing, actual effects and receipt of messages require in-game verification. Saves before ordering and after completion, `game.log` and `error.log` are useful for investigation.

## Station test 0.3.2

**Archived procedure.** This is the first step of the [specification](TZ_RING_CITADEL_EN.md). The probe was in `TMP/RBG_SSM/4k/target_032/mod/`. Ordinary starbases keep the 0.3.0 editor. On rings and deep space citadels the Templates button registers the selected object for testing. The full editor and equipment orders on these targets remain disabled.

1. Restart and load a copy of `TEST-2`. While paused in Deneb, select the ring at Avangard and two different deep space citadels. Use empty queues with free defense slots. Click Templates on each object. It is next to modules on the ring and buildings on the citadels. No separate window opens. Once the design is ready, the button should become inactive and its tooltip should say “Design ready.” A separate tooltip explains when other stations already hold all test designs of that type.
2. Open Defenses → Defense Designs on each of the three objects. Order one free test per object. Look for “SSM · Test · Orbital Ring” on the ring and “SSM · Test A” and “SSM · Test B” on the first and second citadels. Reopen any list that was already open before clicking. Verify that the primary starbase and the third citadel have no such entries.
3. Save `SSM-1` before unpausing. Let all three jobs finish and save `SSM-2`. If a button or design is missing, identify the object and save the current state. Keep the main campaign separate. The test design definitions remain with the empire.
4. Expect `READY`, `MATCH` and `PASS` for each of `ring`, `a` and `b` under `RBG_SSM_4K probe` in `logs/game.log`. Check [Deneb queues](TZ_RING_CITADEL_EN.md#verification-and-acceptance) in the saves, verify removal of temporary ships and preservation of existing installations, and inspect `logs/error.log`.

Repeat builds matched byte for byte. The model rejected incorrect bindings and covered all six levels. In the game, the selected targets matched the completed orders on the ring and two citadels. Test copies remained in `TEST-2`. This probe neither installed equipment nor sent SSM notifications.

## Version 0.3.0

The player-tested [0.2.5 build](TZ_025_EN.md) is now the release with the same game scripts. Standard starbases have ten templates. Slots 01 and 02 remain locked for editing until the last reserve unit returns. Slots 03–10 retain their existing behaviour without reserves.

The [next stage specification](TZ_RING_CITADEL_EN.md) and [equipment catalogue](CATALOG_RING_CITADEL_EN.md) cover orbital rings and deep space citadels. Version 0.3.0 only supports regular starbases.

## Trial 0.2.5

After a successful order the owner receives one “Template Construction Complete” notification with the starbase name and template number. It lasts 30 game days and links to the starbase system. The Economy category has a separate “SSM — Template Construction Complete” setting.

1. Hover over the first checked building and uncheck it before moving any rows. Repeat after switching 01 → 02 → 01. Check the composition and look for `rbg_ssm_d_pick` in a fresh `error.log`.
2. Queue a mixed template before a regular defense platform. Check for one message, the correct base and template, sound and system link when the template finishes. The next order can still be in progress. Two completed SSM orders should yield two notifications. A canceled order should give no success message.
3. Disable SSM and native construction notifications in turn. For each configuration complete a template and build a regular starbase module. Check the messages, installed items and `game.log`.

## Trial 0.2.4

On the Equipment tab, entries that pass the game's normal catalog filter remain visible. Hover over a disabled add control to see the reason. The [full list](TZ_EQUIPMENT_RULES_EN.md) covers five incompatible pairs and nine buildings with module requirements.

1. At an empty base, add a Shipyard. Verify the Beastport is blocked, remove the Shipyard and try the reverse order. Both modules must be unlocked. Separate templates can use opposite choices.
2. Add a Trade Hub and an Offworld Trading Company. Move the hub below the company or remove it. Check the Save tooltip and saving during a slot switch. Restore the hub above the company. Repeat at a station with an installed hub, which already meets the prerequisite.
3. Save the company alone at a base with an installed hub. Open that template at an empty base. Repair the order or cancel the edit. Verify cancellation preserves the original record.
4. At an eligible Citadel, put a Beastport before the Dragon Hatchery. Check the total and duration, order both and verify installation. Repeat with a Shipyard. Check RU and EN tooltips and fresh game logs.

## Trial 0.2.3

Restart Stellaris and use a save copy. Order rules and the [reserve test](#trial-022) still apply.

1. Open the editor at an empty base and one with defenses. Hover over Back and switch 01 → 02 → 01. Check `logs/error.log` for errors reading `rbg_ssm_4k_df_d_used`.
2. In Russian and English, check the icon and red amount for a shortage. An order requiring 18.75 dark matter with 14 in stock should show 4.75. Change the stock while paused and hover again without reopening the window. The line should disappear when stock is sufficient. Check precision with 0.00001 and 100003.00005 as well.
3. Cancel a mixed order, place it again and let it finish. In `logs/game.log` check `slot=`, `balance=` and the owner. Compare `order=`, `row`, `expected=` and `actual=` for each delivered row against the counts by design at the base. Look for missing numbers, a stray `$` or `Unknown property` errors.
4. Compare private memory in 0.2.2 and 0.2.3 using the same save and playset. Measure after the main menu settles, after loading and after the same number of editor openings.

## Trial 0.2.2

In tooltips for 01 and 02 the [golden lock inside a turquoise ring](artwork/rbg_ssm_4k_reserve.png) marks the order reserve. Each purchase holds one unit of its template until completion or cancellation. Check the color and gray icons, queue and cancellation. Slots 03–10, standard platforms and ion cannons should have no lock. Check fresh `logs/error.log` for any missing icons related to `rbg_ssm_4k_reserve_1` and `rbg_ssm_4k_reserve_2`.

1. Restart and load a copy of `TEST-1.sav`. At Hamkad compare [template 01](TZ_TAB_TOTALS_EN.md). With Soviet sections unlocked, Equipment takes 11 days and 9 992.5 alloys. Defenses takes 2 days and 98 050 alloys. The adjusted total is 12 days, 108 042.5 alloys and 15 215.75 minor artifacts. With 14 of 18.75 dark matter, check for a shortage of 4.75. Switch tabs, change the target while paused, compare tooltips and inspect an ordinary event window.
2. The [three-base test](RESEARCH_TEMPLATE_LOCK_EN.md) uses two independent balances of 1 000 000. Buy 01 at two bases and 02 at a third. Open the editor and find `RBG_SSM_4K reserve` in `logs/game.log`. Expect 999 998 and 999 999. Verify that the balance appears after `balance=`. Slots 01 and 02 should allow viewing and navigation. Slots 03–10 remain editable.
3. Cancel the first 01 order. Its remaining balance of 999 999 keeps the lock. Reload, recalculate and finish the second 01 order. Expect one delivery and 1 000 000. Separately test loss of the base, rejected installation, free construction and duplicate refunds. Order a Beastport and a Voidworm Lure at eligible bases and check their effects.
4. Keep the pre-test save separate. Stop if an extra unit is charged, a refund is incorrect or the lock sticks. A [control build without reserves](../../Instruments/RBG_SSM/README_EN.md#ess-4k-variant) is available for comparison. Use the `--vanilla` variant if RB_ST is disabled.

## Load order

Restart Stellaris 4.6.2 (9281). Use a **single-player save copy** at 100% UI scale. Enable one editor in the playset. Standard SSM uses the same identifiers. Load the mods in this order from top to bottom.

1. UI Overhaul Dynamic
2. UI Overhaul Dynamic - Improved Text
3. Proper 4K UI (x1.8) for UIOD
4. Expanded Starbase Slots 4K
5. RBG_SSM_4K - Space Station Manager 4K

The [0.4.0 release](../../RBG_SSM_4K/mod/descriptor.mod) depends directly on Expanded Starbase Slots 4K version 1.0.0. The release lives in `RBG_SSM_4K/mod/`.

**Ship class icons.** The build includes two sprite sheets based on Proper 4K UI (3846408463). Each retains the original 70 frames and adds the Station icon at frame 71 for SSM templates.

## Opening the editor

At a starbase you own, open **Command → Modules → Templates**. Even when paused, opening the editor checks all ten service designs, grants missing designs and refreshes the calculation for this base. A warning appears beside the starbase name for the selected slot if its design is missing or duplicated. The next opening retries missing designs and leaves duplicates intact.

The [0.0.23 window](TZ_WRAP_EN.md) opens at screen center and may cover part of the starbase. It measures 1440 × 1944 pixels at 100% UI scale. Selection and creation share a row below the header. Switching slots does not repeat design grants. Drag the editor by its header. It stays bound to the base where you opened it. To calculate for another base, close the editor and open Templates at that base. Save writes the current template and refreshes the quote. Cancel, X and Esc close the editor and discard the current draft.

There are 10 templates with 300 positions each. The counter adds modules and buildings together. Add actions stop at 300 positions. You can save a template even if the selected base is too small. Each number 01–10 has a defense design. Show in construction menu starts unchecked. After saving, the choice applies to every owned regular starbase from starport to citadel. Cancel keeps the previous choice. Clearing the checkbox and saving hides the offer and keeps the design in the collection.

Adding a Shipyard, Anchorage or Trade Hub again increases its target on the same row. “−” reduces the quantity, “×” removes the entire group and the arrows move groups. Fleet Academy, Crew Quarters and Hydroponics Bay can each be selected once. Installed buildings count towards the target.

The regular starbase catalog has 22 modules and 55 buildings. It checks `potential` against the original base and its owner. Both catalogs, the composition and the estimate use native scrollbars and a wheel factor of 16, up from 8. Both ESS grids retain their own scrollbars.

Each catalog fits four full rows, the composition fits five and the estimate fits four. Icon fields measure 112 × 112 pixels. The 450 × 112 name fields in the catalogs and composition allow room for up to three lines with word wrapping. The estimate gives names 698 pixels of width. Hover over the ideology beacon to read its full dynamic name.

The preview shows target, built and missing quantities. Installed items count toward the target. A missing local condition, such as a Nebula Refinery outside a nebula, skips the item without changing the target. Skipped items use no slots, resources or time. Missing technology, conflicts, incorrect order or insufficient space block the whole purchase. Hover over a failure for details.

In 0.0.21 the [empire limit](TZ_EMPIRE_LIMIT_EN.md) includes the ordinary construction queue. The editor shows “Already built” for an Interstellar Recruitment Office on this base and “Empire limit reached” for one elsewhere in the empire or under construction. You can buy the remaining work in both cases. If nothing remains to build, the order is unavailable.

## Selecting defenses

Open **Defenses** to the right of **+ New**. The top left lists platforms and the top right lists ion cannons. Each catalog shows the first 73 designs of its type even at an empty base. Click **+** next to a design. Repeated clicks increase its target in the same row. A platform uses 1 defense point and an ion cannon uses 8. A template holds up to 73 distinct defense designs separately from the 300 equipment positions.

Set the desired totals in the middle with minus and plus. The cross removes a target and leaves installed units in place. The lower table shows the target, local count, shortfall and skip reason. Both tabs share one draft, visibility checkbox, Save and Cancel.

For each name the editor looks for a built unit of that design in the empire. If none exists, it shows the type, number and “Name unavailable”. If the design itself disappears, remove the row and select it again. Save a visible template and hover over it under Defenses → Defense Designs to see the remaining work. Open the editor at the desired base to refresh the calculation after switching bases.

The usage row shows slots before and after construction and an approximate limit marked “≈” even at an empty station. Hover over the usage or time row for hull, installed module and building contributions, owner modifiers and separate readings from the station ship. The native usage fraction includes queue reservations. A discrepancy of at least half a slot triggers a warning. Check the station with an empty queue.

Base time sums the work still required at this station. Estimated time includes each category’s bonuses. Tabs display whole days. Fractional durations are summed before rounding up once for the combined order. Waiting time in the queue is excluded.

**Recalculate** to the right of Defenses updates the price on either tab, including while paused. It preserves the current template and unsaved edits. Unit prices for platforms and ion cannons update automatically when a single-player save loads, when opening the editor without a cached price and after relevant research. Each station has its own total cost and build time.

The standard [platform](TZ_PLATFORM_TECH_PRICE_EN.md) and [ion cannon](TZ_PLATFORM_ORDER_EN.md) rates apply until the owner researches `rb_st_soviet_technology`. [Soviet allocations](TZ_REFINEMENTS_EN.md) then apply to every design regardless of its actual sections. Each resource is maximized independently within the power budget and unlocked parts. Native prices for individual units may differ. The selected designs are delivered. An incomplete quote blocks purchase.

## Order price and duration

Slots 01–10 have independent quotes. Opening the editor and saving a template update the order price only on the selected station. The [13 components](PLAN_EN.md) with completion effects are enabled. Existing requirements and limits still apply. A refusal shows the amount still missing after bonuses next to each resource icon.

Hover over the desired template in Defense Designs. The saved order summary should appear below the native stats. The number 21600 refers to the service hull. Compare the queue with Time to build. Each composition row lists its target and remaining quantity. A resource shortage preserves the quote. Completed groups show zero remaining. If local conditions or an empire limit prevent installation, the row explains the skip.

The price is calculated per resource. Module and building durations are added after adjusting each type separately. The totals tooltip shows the owner's reading on the left of each pair and the station ship's reading on the right. Calculations currently use the owner's values. Compare them with manual construction at both bases. For example, a 45% module discount gives 27.5 and 110 alloys before rounding. Without acceleration the durations match the table.

1. Restart the game and load a copy of `TEST.sav`. For timing, select the neutral option under the TCTE military construction policy (06). The original save uses ×3,201 acceleration.
2. At Deneb open 01, raise the Shipyard count from 13 to 14 and save once with visibility enabled. Keep the Fleet Academy, Crew Quarters and Hydroponics Bay. Both stations already have them.
3. Use ESS to provide at least 154 module slots at Acrux A. At each base open the editor, check the line under the loadout and close it. Reopen **Defenses → Defense Designs**. If the calculation is stale, reopen the editor at that station.
4. While paused, compare the menu price and duration with the estimate at each base. If a nonzero order appears free, resources differ or the technical 21,600 days appear, postpone purchase and capture the tooltip. When they match, place one order at each base and check payment, dates and results. Keep the template and equipment unchanged until completion.

| Base | Shipyards | New slots | Alloys without discounts | Days without bonuses |
|---|---:|---|---:|---:|
| Deneb | 13 → 14 | 154 | 50 | 180 |
| Acrux A | 10 → 14 | 151–154 | 200 | 720 |

Two bases with 10 and 12 Shipyards also support the original [target of 13](../RBG_SSM/TZ_PLATFORM_DESIGN_EN.md#cost-and-duration-test-0012). Without bonuses expect 150 and 50 alloys, 540 and 180 days.

## In-game checks

**Check 0.3.0.** After restarting, open the editor, place an order and check the [notification](#trial-025) in a save copy. The 0.2.0 figures below use earlier pricing rules.

**0.2.0 baseline.** Restart the game. In a copy of `TEST-1.sav` dated 2210.06.17 leave the construction speed setting unchanged. While paused, open template 01 at Khamkad with an empty queue. Click Recalculate and check [all six designs and the resource breakdown](TZ_PLATFORM_ORDER_EN.md#template-01-at-khamkad). Expect 5,250 alloys and 425 minor artifacts per cannon. The complete adjusted order should cost 78,602.5 alloys and 13,987.75 minor artifacts and take 12 days. Stop before purchase if figures differ.

1. Save the template and check it in Defense Designs. The save has 14 dark matter. Equipment requires 18.75 for the resonator. The order should be unavailable.
2. In the test copy only, deselect all objects and run `effect add_resource = { sr_dark_matter = 5 }` in the console as the player empire. Check the summary again at 19 dark matter. Purchase the template once while paused. Check for one queue entry and 0.25 dark matter remaining. Test cancellation, refund and no delivery separately, then reorder from the original copy.
3. Leave the queue, template, designs and quote unchanged until completion. Expect 150 modules, 18 buildings, 23 platforms and 4 cannons. Defenses should occupy 55 points. Check doctrine, the `RBG_SSM_4K: order 1 row` entries in `logs/game.log` and errors in `logs/error.log`. Reopen and reload to verify that nothing remains to build. Increase one platform target by one and check a single-unit order.

**Defense-only checks.** Open Defenses at Hamkad in a copy of `TEST.sav`. Check for 12 platform designs and one cannon design. Four different platform targets of 3, 4, 6 and 4 plus four cannons should yield 0 → 49 with an estimated limit of 230. For 31 platforms and 7 cannons expect 0 → 87, 5,220 base days and 2 estimated days with both rates at ×3201. Cancel changes before the next test.

Select 13 Admiral Ushakov platforms and 10 Nikolai Basov cannons. In `TEST.sav`, expect 0 → 93 at Hamkad and 154 → 173 in the [Deneb example](TZ_DEFENSE_EDITOR_EN.md). Compare the projected limit with the native display. Close the editor, check the tooltip, reload the save and verify names after upgrading or deleting a design. Loss of a required design must block purchase. Check `logs/error.log` for the errors listed in the [specification](TZ_DEFENSE_LAYOUT_EN.md#corrections-in-014). At Deneb expect an estimated 552 slots. At the same rates, the three missing platforms and two cannons require 1,140 base days and 1 estimated day. If values differ, inspect the totals tooltip and native queue.

**0.1.1 checks.** Use a save copy with all ten slots visible. Use only Shipyards in 01, 02 and 10. Open and close the editor at each of two bases. Compare the summaries in Defenses before ordering. The table gives alloys and days without bonuses.

| Slot | Target | Base with 10 Shipyards | Base with 12 Shipyards |
|---|---:|---:|---:|
| 01 | 13 | 150 / 540 | 50 / 180 |
| 02 | 11 | 50 / 180 | Target met |
| 10 | 14 | 200 / 720 | 100 / 360 |

Test one order at a time from the original save. Check cancellation, reloading during construction and final counts. Then order two templates with different components at one base. If the first order changes the second order’s shortfall, check that the outdated plan is rejected without further installation. Avoid refreshing the quote between completions in this test.

**0.0.24 Defenses check.** Save visible slot 01 with 13 Shipyards and one Crew Quarters. At a base with 10 Shipyards and Crew Quarters with no bonuses, expect 150 alloys, 540 days, “Shipyard ×13, build 3” and “Crew Quarters ×1, build 0”. Compare with a different base and repeat during a resource shortage, after building and after reloading. Check that the price appears once and stale numbers are hidden. Compare the Station icon on 01, 02 and 10 with [concept 02](artwork/rbg_ssm_4k_icon_concepts.png). Check the platform and ion cannon icons, queue, shipyard, fleets and outliner.

**Icons and labels in 0.0.23.** After restarting, open a save copy and a template with a Shipyard and a Fleet Academy. Compare both icons in the catalogs and composition with the regular base menu. Check that Shipyard fits on one line. If a Voidlure or Nebula Refinery is available, check that a long localized name wraps without clipping in the catalog and composition. Compare it with the estimate and tooltip. Reorder groups and scroll each list to the bottom and back. Edit the template and select another number. Check that the save prompt appears at the center and all three choices are accessible.

**Empire limit in 0.0.21.** Put an Interstellar Recruitment Office and Crew Quarters in template 01. Check for 100 alloys and 900 days at an empty base without bonuses. Queue the office normally at another owned base and refresh the estimate. Only Crew Quarters should remain at 50 alloys and 180 days. Also test an installed office, an orbital ring, queue cancellation and two simultaneous orders.

**Check 0.0.24.** In a save copy, open Templates on Deneb while paused. First check that the editor opens without crashing and displays the base name and both catalogs. Close and reopen it. Check for duplicates and confirm the green success label is gone. Drag the header and check that the base window stays put. Add six different items. Try the wheel and drag the thumb in each of the four lists. Change the map selection and check that the name and estimate still refer to Deneb. After each of Save, Cancel, X and Esc, check reopening, template contents, stray scrollbars, map zoom, the regular selection menu and outliner scrolling. Search the new `logs/error.log` for `rbg_ssm` and `Invalid context switch`.

**Check 0.0.16.** On a save copy, set template 01 to 300 anchorages. Check for one row showing 300, a 300 / 300 total and disabled add actions. Remove one anchorage, add Crew Quarters and reopen the saved template. To test installation, order more than 100 identical modules on a base with enough free slots and no gaps. Check the final count.

In the open editor, point at icons, names, counts and buttons. Check that only the list under the pointer scrolls. Reach the last row and scroll back up. The game may still count hidden rows. If you see empty space at the bottom, check whether the wheel brings the rows back into view. Switch bases and reopen the template.

**Check 0.2.0 startup to the main menu.** Monitor Stellaris private memory and available Windows memory. If loading stalls and usage continues to climb rapidly, stop the process while there is still headroom. Check the new `logs/error.log` for `rbg_ssm_4k_need_` and `cannot reassign operation`. Once the menu loads and memory stabilizes, use a save copy to test opening the editor, changing quantities, reordering and reopening at a different base.

1. At an empty base with no bonuses choose 10 Shipyards, Crew Quarters and a Nebula Refinery. Expect 650 alloys and 2,340 days inside a nebula. Outside, expect 550 alloys and 1,980 days. Return to the first base without editing the template.
2. Test wheel scrolling to the last row, changing bases at the end of a list, shortening lists, reordering and counters. Compare availability with the native menu. If the base has no Shipyard, place one before the Fleet Academy.
3. Check the [mixed order and separate Zro discount](../RBG_SSM/TZ_CATALOG_EN.md#reference-calculations). Change a discount before purchase, refresh, test insufficient stock of one resource, remove Zro from the order and vary defense platform bonuses. Check rounding and actual completion dates when a bonus changes during construction.
4. Save 01 and 02 with different checkboxes. Check visibility after switching bases and reloading, including discarding unsaved edits.

| Saved 01 | Saved 02 | Expected SSM groups |
|---|---|---|
| Off | Off | None |
| On | Off | 01 only |
| On | On | 01 and 02 |
| Off | On | 02 only |

## Purchase and completion

1. Open **Templates** on the station where you want to build. The button is next to Modules on starbases and orbital rings and next to Buildings on deep space citadels.
2. Select the template number and click **Recalculate**. Repeat this step on each station, even when using the same template in the same system.
3. If you made no changes, click **Cancel** to close the editor. The station keeps its updated quote. If you edited the template, click **Save**.
4. Open **Defenses → Defense Designs**, check the price and build time, then order the template.

**Warning!** Gaps in the module or building row may cause the template to replace components at the end of that row. Fill gaps manually before ordering to keep those components.

Writing starts at the installed count in each row plus one. Each item advances the index even when it replaces another item. Check for a warning in the purchase tooltip when adding to a nonempty row. Check the [price and duration](#order-price-and-duration) of the selected template before purchasing. Rollback and refunds after payment are not guaranteed.

Check for a single queue entry and a single charge. Compare the order of new items with the saved groups. A fully satisfied template must be unavailable for repeat purchase. During construction, leave designs unchanged and avoid reopening the editor or placing additional orders on that station. You can open the editor and recalculate the same template on another station. A mismatch after payment may interrupt delivery without an automatic refund.

The SSM service platform does not reserve the limit. If another base takes the limit during construction, installation skips the office without a refund or a shorter build time. If the limit becomes available, installation omits the previously excluded office. This check uses the last quote on that base. Leave slots 03–10 unchanged until the paid order completes. Editing it and refreshing the quote at the same base may change the original paid plan.

Verify that the service platform disappears. Existing defenses should remain and new units should occupy capacity according to their designs. For conflicts or incomplete delivery check the in-game message and `logs/game.log`. Installation does not retry automatically.

## Reading the labels

| Location | Expected labels |
|---|---|
| Editor | “Template 01” through “Template 10” according to the current record number |
| Defense group headers | “Template 01” through “Template 10” according to saved checkboxes |
| Design rows | One matching class per visible group |

## Build results

**0.3.0.** All 66 files other than the descriptor matched player-tested 0.2.5 byte for byte. Only the version changed in the descriptor. The release matched the rebuild with RB_ST and reserves.

**0.2.5.** The RB_ST trial with reserves contains 67 files, 23,928,936 bytes, 2,587 controls, 5,218 `defined_text` blocks and 8,249 paired RU and EN keys. All three 4K variants matched their repeat builds. The model covered slots 01–10, two bases, repeated events, consecutive orders, rejections and skips. An order for 168 equipment items, 23 platforms and 4 cannons produced one message. Simulated shipyard or platform shortfalls suppressed success messages. [In-game verification](#trial-025) remains with the player.

**0.2.4.** The RB_ST reserve trial contains 66 files, 23,891,147 bytes, 2,587 controls, 5,218 `defined_text` blocks and 8,237 paired keys. Add conditions and effects use matching IDs for all 77 catalog positions and all 77 composition rows. Model checks cover conflicts, draft corrections, saving, cancellation and both hatchery installation sequences. Both `TEST-2` records pass the relationship checks on an empty base. At Khamkad, installed Shipyards prevent saving the second record with a Beastport.

**0.2.3.** The RB_ST reserve trial contains 66 files, 2,587 controls, 5,218 `defined_text` blocks and 8,204 paired keys. Button conditions use 457 shared triggers. Pricing with RB_ST uses 327 calls to 57 shared effects. Without RB_ST there are 82 calls to 16 effects. After expanding the calls, pricing and button text matched 0.2.2 byte for byte in all three variants.

| 4K variant | 0.2.2 bytes | 0.2.3 bytes | Reduction |
|---|---:|---:|---:|
| RB_ST and reserves | 29,115,003 | 23,848,206 | 18.09% |
| RB_ST without reserves | 28,844,521 | 23,595,411 | 18.20% |
| Neither RB_ST nor reserves | 26,491,002 | 21,753,789 | 17.88% |

The table shows total file size. Stellaris private memory requires in-game measurement. Model tests covered the ±0.5 boundaries, missing readings, logging all 73 rows, stopping on a mismatch, repeat delivery and temporary counter cleanup. An additional run exercised 73 rows with existing defenses for each of the ten templates. The model checks shortage amounts. Check display precision and updates while paused separately in game.

**0.2.2.** The RB_ST reserve build contains 65 files, 2,587 controls and 8,205 paired keys. The new files are 22 textures and one sprite file. Price and construction scripts match 0.2.1. Only log lines changed in the reserve script. The RB_ST control without reserves differs from its 0.2.1 counterpart only in the descriptor version. The three-base model recorded balances of 999,998 and 999,999 for two orders of 01 and one of 02. Cancelling one 01 kept the lock until the second completed. Charging and cancellation were simulated. Rendering and native refunds require in-game verification.

**0.2.1.** The reproducible reserve trial contains 42 files, 2 587 controls and 8 203 paired keys. The build without RB_ST and reserves contains 38 files and 8 199 paired keys. Checks covered Hamkad totals and shortages for ten resources. With installation requirements satisfied, the model processed 130 component and slot combinations without duplicate delivery. Purchase and cancellation balance changes were simulated. An in-game test is still required.

**0.2.0.** The player confirmed ordering and construction in 0.1.9. All 37 game files matched byte for byte in 0.2.0. The version changed in `descriptor.mod`.

**0.1.9.** All 38 clean build files matched the trial. Tests covered 16 platform and 8 cannon research sets. The Khamkad model checks shortages, delivery, a duplicate event and one additional unit.

**0.1.8.** All 38 clean build files matched the distribution. The emitted effects matched an independent slot model on 16 technology sets. Launch and in-game verification remain with the player.

**0.1.5.** Synthetic tests cover Hamkad and Deneb, upward rounding, queue reservations, stalled orders, speed changes, a mixed template and all ten slots. Both SSM variants passed and all 34 4K files matched. Actual station modifier reads, rendering and calendar duration require player verification.

**0.1.4.** The Hamkad model found samples for 12 platform designs and one cannon design. The five selected designs need 49 slots. In the Deneb model targets of 13 and 10 left 3 and 2 to build, taking usage from 154 to 173. Checks covered owner and station ship modifiers, rounding down and an unknown limit. Both variants passed synthetic checks. All 34 trial files matched the 4K distribution. Verify the model results in game.

**0.1.3.** Both variants passed synthetic checks. All 34 trial files matched the 4K distribution. Checks covered 2,581 controls, 4,430 localization lookups and 7,360 key pairs. The largest container holds 995 graphics against the 1,024 boundary. The model covers 73 distinct designs, duplicate names, absent samples, stale references and all ten slots. The Hamkad and Deneb examples yielded 0 → 93 and 154 → 173 slots. In-game rendering still requires verification.

**0.1.2.** Both variants passed synthetic checks. All 34 trial files matched the 4K distribution. Checks covered 2,514 controls, 5,743 localization key pairs, shared scroll areas and ten independent slots. In the Deneb model, 3 platforms and 2 cannons increased usage from 154 to 173. Checks covered 18 and 19 free points, repeated selections, switching bases, lost references and blocking purchases with defenses. Display and capacity need in-game verification.

**0.1.1.** Both variants passed synthetic checks. All 31 trial files matched the 4K distribution. Checks covered 1,396 controls, 3,406 localization key pairs, 70 modifiers and quotes for every slot on two bases. The model tested each order through completion, editing a different slot, independent orders and stale plan rejection. Startup, memory and native queue behavior need in-game testing.

**0.0.24.** Both SSM variants passed. All 31 files in the 4K trial matched the working build. Checks covered 1,396 controls, 1,716 pairs of localization keys, automatic design checks, the order of 77 groups, summary text selection and numbers. Frames 1–70 matched the source pixels in both sheets. Check frame 71, summary display and access to the selected base’s variables in game.

**0.0.23.** Both SSM variants passed the synthetic checks. All 28 files in the 4K trial matched the distribution. Only the editor layout and version differ from 0.0.22. All heights and vertical coordinates are unchanged. Checks covered 231 name fields, button placement and scrollbar clearance. Font metrics predict up to two lines in Russian and one in English for the 77 static names at 450 pixels. All fit on one line at 698 pixels. Actual wrapping, dynamic names and icon rendering need in-game checks.

**0.0.22.** Both SSM variants passed the synthetic checks. The 4K trial matched all 28 distributed files. Only the editor layout and version differ from 0.0.21. Checks covered the 154 icon fields, bindings for 82 variants, label widths, positioning at both resolutions and overlap. Validation rejected the old layout and seven deliberate size and spacing errors. Rendering, input and scrolling require in-game checks.

**0.0.21.** Both SSM variants passed. The 4K trial matched all 28 distributed files. The model covered free and occupied limits, a foreign base, a regular queue, changes in both directions and rejection of changes to unrelated groups. All 82 icon bindings passed filtering and reordering checks. Rendering and queue coverage on orbital rings require an in-game check.

**0.0.20.** During the second crash at 16:46:47 on 26 December 2026 the engine was processing the hidden `alien_message` field of event `rbg_ssm_4k.2`. It encountered a null pointer while resetting scrolling. Restored the field height and its internal scrollbar. Checked 43 native window and option bindings. Validation rejects the 0.0.19 layout. The seven `prev` and `owner` scope errors recurred in the 0.0.19 log. Version 0.0.20 checks the scopes inside the calculation conditions. Check opening the window and review the fresh log after restarting the game.

**0.0.19.** Stellaris 4.6.2 crashed when opening the 0.0.18 editor at 16:39:16 on 26 December 2026. The dump shows event `rbg_ssm_4k.2`, the `portrait` lookup, a `GFX_invisible` object and a write to `0x200` after a failed type check. The updated layout restores native portrait and flag types. Validation rejected the previous file and each of three individual invalid substitutions. Both builds matched across 28 files. Opening the editor and checking for scope errors still require in-game testing.

**0.0.18.** Both builds matched across 28 files. Checks covered 1,397 bindings, 1,541 paired localization keys, the 3840 × 2160 and 3840 × 2400 layouts and four lists. The script model exercised changed selection, loss of the base, saving and cancellation. Input routing, including X and Esc, requires an in-game check.

**0.0.17.** The player reported missing thumbs and failed scrolling. The game logged four missing-background errors.

**0.0.16.** The model installed 300 anchorages in slots 1–300 and rejected the order with 299 slots. The unmodified estimate was 15,000 alloys and 54,000 days. Checks covered the limit, a mixed composition, saving and reopening. Both builds matched across all 26 files. Wheel speed and actual installation require in-game testing.

**0.0.15.** The [layout check](TZ_GROUP_ROWS_EN.md) rejects the former group of 1,463 elements. A repeat build matched all 26 files. Checks covered 1,403 control bindings and the 77-group model. The player verifies rendering and scrolling.

**0.0.14.** The [startup fix](CHANGELOG_EN.md#version-0014) was checked with the model and build comparisons. In-game memory measurements are pending.

**0.0.13.** Compared 26 trial and distribution files. Checked bindings for 1,403 controls, 778 lookups and 1,542 pairs of localization keys. The model runs the mod scripts. Rendering, actual payment through additions to a zero base price and construction progress still need in-game verification.

**In-game check for 0.0.12.** In the [save dated 2210.04.10](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#two-orders-in-version-0012) both queues contain 01 at the expected alloy amounts. Initial progress is zero. The next measurement requires one day of construction.

**0.0.12.** All 23 trial files matched the distribution. Checks covered 171 controls, 77 text lookups and 214 localization pairs. The model checked 0–101 work units and reproduced both rows of the table from `TEST.sav`. Engine handling of local modifiers, actual charges and elapsed days require in-game testing.

**0.0.10.** The player confirmed that the Show in construction menu checkbox controls template visibility in the defense design list. Purchase, loadout installation and removal of the temporary platform still need in-game verification.

**0.0.11.** [Synthetic checks](../../Instruments/RBG_SSM/README_EN.md) covered 21 files, 170 controls, 77 text lookups, 208 paired RU and EN keys, six native icons and a maximum depth of four calls. The model used save data to confirm the Acrux A and Deneb calculations. The player initially reported that the template works but no queue completion notification appears. The [cause and limitations](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md#completion-notification) were investigated separately. Full in-game coverage remains unconfirmed.

**0.0.9.** The player's screenshot from Deneb dated 2210.04.07 shows one row per group. The Russian labels “Шаблон 01” and “Шаблон 02” match in the group headers and class names. Each design lists 50 alloys. Both templates and ordinary platforms show 0 next to the time icon. Both hull definitions specify `base_buildtime = 180`. The queue is empty. Actual construction time and installation remain untested.
