# RBG_SSM_4K 0.0.2 — templates in the defense queue

## Contents

- [Goal and scope](#goal-and-scope)
- [Name in the SSM editor](#name-in-the-ssm-editor)
- [Granting and linking designs](#granting-and-linking-designs)
- [Visibility and purchase](#visibility-and-purchase)
- [Control test 0.0.6](#control-test-006)
- [Graphical culture test 0.0.7](#graphical-culture-test-007)
- [Designs for a regular empire 0.0.8](#designs-for-a-regular-empire-008)
- [Cleanup 0.0.9](#cleanup-009)
- [Multiple components at one starbase 0.0.11](#multiple-components-at-one-starbase-0011)
  - [One row per design](#one-row-per-design)
  - [Reaching the target composition](#reaching-the-target-composition)
  - [Slot selection](#slot-selection)
  - [Fulfillment and checks](#fulfillment-and-checks)
- [Cost and duration test 0.0.12](#cost-and-duration-test-0012)
- [Deferred template application notification](#deferred-template-application-notification)
- [Order fulfillment](#order-fulfillment)
- [Issues in version 0.0.1](#issues-in-version-001)
- [Build checks](#build-checks)
- [In-game procedure](#in-game-procedure)
- [Assessing the result](#assessing-the-result)

**Approved through 0.0.12. Notifications are on hold.** · [Русский](TZ_PLATFORM_DESIGN_RU.md) · [Research](RESEARCH_PLATFORM_DESIGN_EN.md) · [Current 4K build](../RBG_SSM_4K/README_EN.md)

## Goal and scope

Use templates **01 and 02** to test the full sequence. The player manages loadout and visibility in SSM. The Defenses tab offers one order linked to the template number. Upon completion the base receives the saved equipment. The service platform has a fixed configuration.

| Parameter | Requirement for the next build |
|---|---|
| Distribution | `RBG_SSM_4K/mod/` version 0.0.2 for Stellaris 4.6.2 (9281), `supported_version="v4.6.*"` |
| Dependency | `Expanded Starbase Slots 4K` version 1.0.0. Preserve the [window and load order](../RBG_SSM_4K/README_EN.md#load-order) |
| Registration | During implementation update the version in `descriptor.mod` and `RBG_SSM_4K.mod`, preserving the path. Leave playsets, standard SSM and both ESS builds unchanged |
| Test scope | Single player, player empire. Purchases at owned regular starbases from Starport to Citadel |
| Editor | 10 records per empire, up to 100 entries each, six designs with game icons, five visible rows, ordering and counts in the template |
| Orders | Only 01 and 02. Each number supports a single shipyard or a single crew quarters building. The five-entry template in the player's screenshot can be saved. Ordering that entire loadout is outside this test |

Loadout-based price and duration, custom queue entry and cancellation handlers, taking a loadout snapshot at payment, delivering combat platforms, publication and new dependencies are outside this test. These limits apply only to this stage of the [overall SSM specification](TZ_EN.md).

## Name in the SSM editor

- Remove the on-screen keyboard, shortcuts, language and case switches, per-character input, storage, handlers and localization from the 4K build. Remove the former Rename button that activated the keyboard. Migration of old names is out of scope.
- Keep the number, navigation and New controls at the top. Place the design link status and Check designs in the name row. Add a separate **Show in construction menu** checkbox below the list before Save. The marks beside buildings still indicate membership in the loadout.
- The user closed custom renaming. Keep localized names based on the template number. The [study](RESEARCH_PLATFORM_DESIGN_EN.md#design-renaming-in-the-engine) records the limits of native input and writing design names.
- For 01 and 02 the group header and class label use the same number. The purchase list was verified in 0.0.9. The queue label still needs a separate test with an order.
- For 03–10 display the number and available loadout. These records have no dedicated design, name input, active checkbox or order in this test. Avoid spawning ships to read names or renaming unrelated objects.

## Granting and linking designs

1. For 01 and 02 define hulls `rbg_ssm_template_01` and `rbg_ssm_template_02` of class `shipclass_military_station` with `construction_type = starbase_defenses`, `is_designable = no`, `enable_default_design = no` and `takes_name_from_ship_design = yes`. Each has a fixed design with its own name key, one section, essential components and game graphics. Prevent automatic upgrades and player editing. Keep starbase modules and buildings out of the hull components. Leave player auto-generation settings unchanged.
2. Check designs handles both records, including empty ones. Find owned designs through `every_owned_design` and `is_ship_size`. If a number has no design, run `create_ship_design` and `add_ship_design` once for that number, then repeat the lookup. Opening, navigating, saving and starting a game grant nothing.
3. Identify a record by owner and hull type. Refresh the link on opening, switching records and checking designs without recreating an existing design. Use a unique match regardless of text name or numeric ID. Report a missing design if the grant leaves zero matches. For multiple matches display the count. Avoid arbitrary selection, duplicate grants and deleting player designs.
4. A name display failure with a unique link still allows a separate order test. A missing or ambiguous design blocks purchase. Saving a loadout and checking designs leave resources and the queue unchanged.

## Visibility and purchase

**Build 0.0.10.** After [cleanup in 0.0.9](#cleanup-009), restore the conditions below on both hulls. Keep the verified regular design grants without `is_special_buildable`. First check the list without buying anything using steps 2 and 3 of the [scenario](#in-game-procedure). Test paid orders separately.

The checkbox belongs to one template number in one empire and applies to all its eligible bases. It defaults to off. Toggling it marks the draft as modified. Save commits the loadout and checkbox together. Cancel and closing the panel discard changes. Switching records offers save, discard and continue editing. Saving is allowed regardless of the selected base’s capacity and produces no capacity warning.

| Saved state | Construction list on the Defenses tab | Queue |
|---|---|---|
| Unchecked or record still unsaved | Hide the design. The empire retains the granted design | No new order |
| Checked, missing or ambiguous design | Hide the order and show the reason in SSM | Purchase blocked |
| Checked, unique design, unsuitable loadout or base | On an owned regular base show a disabled entry with the reason | Purchase blocked |
| Checked, unique design, conditions met | Allow purchase. Check the template number | One order appears only on purchase |
| Unchecked after purchase (optional test) | Hide the design for future purchases | The paid order remains and completes |

Test separate `potential_construction` and `possible_construction` conditions on each hull following `ion_cannon` in `common/ship_sizes/00_starbases.txt`. Verify in game whether the fixed design is offered under Defenses and can be hidden while preserving the design. A disabled entry still visible when unchecked fails the hiding test. Verify refresh after reopening the tab. Exclude AI, foreign bases, orbital rings, deep space citadels and waystations.

## Control test 0.0.6

Temporary exception for the agreed comparison on a copy of `TEST.sav`. This procedure replaces the regular purchase test for this build.

1. Remove both `potential_construction` and `possible_construction` from `rbg_ssm_template_01`. The 01 checkbox and loadout no longer restrict display or purchase through SSM. Design ownership and native engine restrictions still matter.
2. Keep both 0.0.5 conditions for `rbg_ssm_template_02`. Enable 02 through the normal checkbox. It starts checked in a new 02 draft. A saved record takes precedence. Cancel discards changes.
3. Preserve cost, duration, grants, names and completion handling. Identify 01 as the control without SSM checks in the log. Report the existing visibility result for 02.
4. Test that only 01 lacks both blocks, 01 is independent of the checkbox and loadout, saving and canceling 02 work, occupied rows restrict 02 and completion guards remain intact. Compare the distribution with a clean build.
5. In game, open Defense Designs at Deneb before and after saving 02 with one crew quarters building and visibility enabled. Check both labels, including disabled entries. Avoid purchasing orders. An unsupported loadout or an occupied row may leave a paid 01 order without delivery or a refund.

## Graphical culture test 0.0.7

**Test approved.** Determine whether the preset design field `graphical_culture` affects inclusion in Defense Designs. In 0.0.6, even 01 without SSM conditions was missing at Deneb. The 02 log reported `visibility passed`. These results alone do not establish why the list omitted the designs.

1. Temporarily remove `potential_construction` and `possible_construction` from both hulls. In `common/global_ship_designs/rbg_ssm_4k_orders.txt`, set `graphical_culture = "humanoid_01"` for 01 only, matching the empire in this campaign. Omit the field for 02. Preserve `is_designable = no`, `enable_default_design = no`, equipment, cost, names and completion handling for both. Neither checkbox affects the test. Identify the comparison mode in the log.
2. Compare hull, section and design definitions after normalizing the numbers. The style of 01 must be the sole remaining difference between preset definitions. Check grants without duplicates, absence of both conditions, completion safeguards and a clean build.
3. Restart the game, load a copy of `GAME.sav`, press Check designs and inspect the list at Deneb. Avoid purchases. Save the result separately. Both designs already exist in `TEST.sav` and repeated checks preserve them.
4. Compare the displayed entries with the field on each design in the player's collection. If both values match or both fields are absent, the test failed to create a contrast. If only 01 has the field and both designs are missing, the style alone is insufficient. If only 01 appears, repeat with the style reversed before drawing a causal conclusion.

## Designs for a regular empire 0.0.8

**Test approved.** Check whether 01 and 02 appear for a `default` empire after removing the special design flag. This follows from the [defense list filter](RESEARCH_PLATFORM_DESIGN_EN.md#link-to-the-template) and the 0.0.7 data in `TEST.sav`.

1. Remove both `is_special_buildable = yes` lines from `common/global_ship_designs/rbg_ssm_4k_orders.txt`. Preserve all other 0.0.7 settings, including `graphical_culture = "humanoid_01"` on 01 only. Keep the country type, grants, hulls, conditions, UI and completion logic unchanged. Update both descriptors and the version marker in the log.
2. Check that both designs omit the flag, all other settings match 0.0.7, repeated grants produce no duplicates and a clean build matches the distribution. Preserve existing designs in saves.
3. After a full restart load a copy of `GAME.sav`, press Check designs and inspect Defenses → Defense Designs at Deneb. Record both entries, including disabled ones. Do not purchase either design. Save separately as `TEST_008.sav` and check both designs in the player's collection.

## Cleanup 0.0.9

**Approved.** Preserve [both confirmed design entries](RESEARCH_PLATFORM_DESIGN_EN.md#link-to-the-template) and remove temporary diagnostics from 4K. Scope covers `RBG_SSM_4K`, its generation, checks, registration and documentation.

1. Replace H01, H02, D01 and D02 with “Template 01” and “Template 02” in both languages. Use the current record number in the editor header for all ten templates. Remove the `[GetDate]` experiment, `rbg_ssm_4k_probe`, the global target `rbg_ssm_4k_player`, their handlers and the separate title selection for 02.
2. Remove `graphical_culture` from 01 and the temporary checkbox preset from 02. Keep `is_designable = no` and omit `is_special_buildable` for both. Retain the grant button, duplicate protection, link status and saved checkbox choices. New records start unchecked.
3. Remove experiment, routine grant and successful installation logs, including redundant button calls. Retain error reports, installation checks and single processing of each order. Preserve costs, duration, loadouts, display and purchase conditions. The checkbox still saves the choice without filtering the list. Keep the purchase warning.
4. Remove generator and check code supporting the retired experiments. Verify a clean build, absence of temporary keys and references, localization, repeated grants, save and cancel, completion guards and both editor variants. Update both 4K descriptors. Leave standard SSM, ESS, playsets, saves and historical research unchanged.
5. After restarting with a copy of `GAME.sav`, check two consecutive grant attempts and both labels at Deneb. Avoid purchases. Visibility control, purchase testing and custom names remain separate steps.

## Multiple components at one starbase 0.0.11

**Approved for RBG_SSM_4K.** This section supersedes the 0.0.10 test limits of two template numbers, a single item and an empty row, as well as the previous rule of one row per instance. An order applies to one owned regular upgraded starbase. Its level stays unchanged. Custom renaming is out of scope. Leave the regular SSM distribution, both ESS versions, vanilla files and the playset unchanged.

### One row per design

- Extend the verified owner and hull mapping and independent visibility controls to 01–10. Rechecking designs must preserve 01 and 02 without duplicates. Use one regular design without `is_special_buildable` per number.
- Shipyard, Anchorage and Trade Hub each have one row with a target quantity counter. Fleet Academy, Crew Quarters and Hydroponics Bay each have one unique row. Retain game icons, add buttons and checkboxes in the catalog. Keep counters in the template only.
- The first selection appends a group. Another + in the catalog or row increments the group in place. The − button removes one instance and drops the row at zero. The × button removes the entire group from the draft. Arrows move the whole group. Preserve the appropriate group order, quantities and visibility settings on save, cancellation and reload.
- The 100-position limit applies to the sum of quantities. A group of 13 Shipyards takes one row and 13 positions. Show a position or range in the template, numbering modules and buildings separately. Allow saving without warnings even when the selected starbase has insufficient capacity.

### Reaching the target composition

- Before the first write, subtract the number already installed at the base from each group’s target. Treat negative results as zero. An existing unique building satisfies its target. Surplus equipment alone never triggers dismantling. Disable purchase with separate explanations for an empty template and a fully satisfied target.
- Show target, installed and missing quantities for the selected starbase. A target of 13 Shipyards and 1 Crew Quarters at a base with 10 Shipyards and Crew Quarters requires only 3 module slots. Process groups in saved order. Keep the work list fixed during installation. Do not rearrange existing components. Rows with gaps allow [replacement of equipment](#slot-selection).
- For new buildings check `tech_hydroponics` for Hydroponics Bay and `tech_interstellar_fleet_traditions` for Fleet Academy. The Academy requires an existing Shipyard or a Shipyard group earlier in the order. Explain any unmet dependency and reject the entire order.
- For new Shipyards follow the vanilla system check for regular `beastport` including construction. An `orbital_ring_beastport` is compatible. This accounts for the [Deneb example](RESEARCH_PLATFORM_DESIGN_EN.md#slot-addressing) and supersedes the proposal to check only the selected station. Show this restriction only in an actual conflict.
- For each slot type receiving new components, compare `rbg_ess_capacity` minus all installed items with the required additions. Compare counts with and without queued construction. Block purchase while construction is pending in the affected row. Check defense capacity for the temporary platform. Before payment show actual blockers, including slot shortages for each type. Reject partial orders.

### Slot selection

- In early versions count occupied module and building slots separately. Before the first installation, record the total installed count N and the number of missing instances K for each affected row. Assign slots **N + 1 through N + K**. Start at 1 for an empty row. Leave a row untouched when K = 0. If N + K exceeds capacity in any affected row, reject the entire order.
- Advance the index for the affected row by one after each step, including replacements. Continue from that row’s current index across groups. Never recount N within the order. Omit gap detection, component overrides for `replaceable` and manual range confirmation in this version. The selected range may overlap occupied slots. Leave equipment outside the range unchanged.
- Before payment, show a warning when ordering additions to a nonempty row, even when gaps cannot be detected. In the preview for the selected base, show the planned slot ranges for affected rows. Keep saving free of warnings. Gaps alone do not block purchase.

> **Warning!** If a module or building row has gaps, the template may replace existing components near the end of the row. To keep them, fill the gaps manually before ordering.

### Fulfillment and checks

1. For this test, one order costs **50 alloys for the entire order and takes 180 base days**. Label these values as test parameters in the interface. Pricing and timing the missing items and applying modifiers belong to [sections 5 and 6](TZ_EN.md#5-base-cost-and-construction-time).
2. In `on_ship_built` handle each owned temporary hull once. Before installation recheck the owner, base, number, contents, demand, technologies, queue and capacity. On conflict, install nothing and report the reason. Generate explicit indices for `set_starbase_module` and `set_starbase_building` within the ESS limit. A replacement may leave the total unchanged. Check target quantities at the end and report any shortfall. Never retry a write automatically. Remove only the identified temporary instance. Rollback and refunds after payment are not guaranteed.
3. Update both 4K descriptors during implementation. Check both builds, localization, call depth, all numbers and repeated design delivery. Cover 0/1/99/100 positions, deleting and moving a group, quantities equal to, below and above target, an existing building, dependencies, both Beastport types, the last available slot and a one-slot shortage. Model gaps in both rows, same-type replacement, no repeated writes to one slot, preservation outside the range, changes of base or counts, repeated events and ordinary platforms.
4. In a copy of `GAME.sav` set **13 Shipyards** at Acrux A with 10 already present and include the existing Crew Quarters. With 150 occupied and 152 available module slots the order should be one slot short. Expand to at least 153 via ESS, check slots 151–153 and place the order. Expect 13 Shipyards, the original 150 modules and all 17 buildings intact. A repeat purchase is disabled.
5. In Eriga upgrade the outpost and provide three free module and two building slots at the empty base. Select “Shipyard → Anchorage → Shipyard → Fleet Academy → Crew Quarters”. Check four rows, five positions, two consecutive Shipyards before the Anchorage, both buildings, the queue, removal of the temporary platform and campaign reload. Testing the effect of clearing visibility during construction is optional.
6. On separate copies of the [Deneb save](RESEARCH_PLATFORM_DESIGN_EN.md#finding-the-first-free-slot) `TEST.sav`, check the warning and two orders. With 147 modules, targets of 10 Shipyards, 10 Anchorages and 10 Trade Hubs in that order require one of each. They replace three hangars in slots 148–150. Slots 2, 16 and 34 stay empty. A target of 13 Shipyards with 9 installed needs four writes. Reject at capacity 150 and use slots 148–151 at capacity 151. All 18 buildings stay in place in both tests. Separately model a building row with 18 occupied slots and one missing design. The first write to slot 19 can replace the Command Center.

## Cost and duration test 0.0.12

**Approved for RBG_SSM_4K.** Check whether the same design 01 gets different base costs and durations in the native queues of two bases. See the [calculation for missing components](RESEARCH_PLATFORM_DESIGN_EN.md#calculating-additions-from-the-save). Slots 02–10 retain the control values of 50 alloys and 180 base days.

1. For saved template 01, calculate N at the selected base from the six deficits in 0.0.11. A missing Fleet Academy counts as two units of work, all other missing components count as one each. Target `50 × N` alloys and `180 × N` sequential base days. Block purchase at zero deficit. Leave component discounts and speed bonuses out of the manual calculation in this test.
2. Refresh 01 from the saved record on opening the editor at the base, saving and clicking Check Designs. Show the expected values for comparison with the game. Block purchase of 01 with a refresh hint when the calculation is missing or stale. Draft changes do not affect prices. Repeated checks must not stack modifiers.
3. Test a separate economic category for hull 01 and two local starbase modifiers. Apply a cost bonus of `N − 1` to 50 alloys and a hull speed bonus of `120 / N − 1` to a technical duration of 21,600 days. The factor 120 exceeds the maximum of 101 and divides evenly by 1, 2 and 3. Skip division at zero. Leave charging and construction to the engine. Preserve other designs, fulfillment, notifications, ESS and playsets.
4. Update the generator, checks, documentation and both 4K descriptors, keeping the path. Compare trial and live builds. Check independent bases, repeated refreshes, drafts, target and station changes, zero, the Academy, maximum composition, other slots and localization.
5. In a copy of the game without TCTE acceleration, open one template targeting 13 Shipyards at bases with 10 and 12 installed and enough space. Expect 150 and 50 alloys, 540 and 180 days without bonuses. Compare the editor, menu, charges, progress and completion dates. Repeat with acceleration and check a regular platform. Keep the composition fixed until completion. The editor alone cannot confirm queue behavior.

## Deferred template application notification

**The notification proposal is unapproved.** [Research](RESEARCH_PLATFORM_DESIGN_EN.md#completion-notification) supports reporting fulfillment of an individual order. The state of other orders remains unknown.

1. After checking all six targets and before removing the service instance, send the owner one message via `create_message` using `STARBASE_CONSTRUCTION_MESSAGE_TYPE`. Include the localized template name 01–10 and the starbase name. Example wording is “Template 01” applied — Acrux A Station. The message should navigate to the starbase or its system and last 30 days, matching error notifications.
2. Retain current rejection and shortfall reports without sending a success message. Do not claim the entire queue is empty. Leave the queue, installation, price, duration, regular platforms and ESS unchanged.
3. Check both build modes and localizations. In the model check every number, duplicate dispatch, rejection, shortfall and an ordinary platform. In game check a single order, two consecutive templates with different targets and a template followed by a regular platform. Verify message count, name, destination after removal of the service instance and absence of false success.

## Order fulfillment

**The conditions and procedures below apply through 0.0.10.** The 0.0.11 draft has [its own checks](#fulfillment-and-checks).

| Saved loadout for either number | Required result |
|---|---|
| One shipyard, code 1 | Install `shipyard` in the first module slot |
| One crew quarters building, code 5 | Install `crew_quarters` in the first building slot |

Codes come from the [4K catalog](../../RBG_SSM_4K/mod/common/scripted_loc/rbg_ssm_editor.txt). The base price is **50 alloys** per order and the duration is **180 days** per `common/starbase_modules/00_starbase_modules.txt` and `common/starbase_buildings/00_starbase_buildings.txt`. Exclude additional section and component costs. Engine modifiers can change the totals. The game charges once.

1. Before purchase check the supported loadout, available slot, capacity for the service platform and ordinary component restrictions. For this test the entire destination row must be empty including current and pending orders. Check `count_starbase_modules` and `count_starbase_buildings` with `include_being_constructed = yes`. In 0.0.10 respect the shipyard restriction on `beastport` in the system. Leave the other row untouched.
2. In `on_ship_built`, select the two SSM hulls directly. Vanilla `is_defense_platform_ship` excludes them. Verify the `fleet.starbase` link and owner. Take the number from the hull and the loadout from the owner's saved record **at completion**. The open draft, current base selection and subsequently clearing the checkbox have no bearing on the result.
3. Recheck the base, loadout and destination row. Invoke the shared effect once with the number and install the component through `set_starbase_module` or `set_starbase_building`. Exclude a second queue, further charges, level changes and replacement of installed equipment.
4. Use `delete_ship` only on the uniquely identified completed SSM instance. Preserve the design, starbase fleet and ordinary platforms. If delivery fails, leave equipment intact, log the number and reason and remove the identified service instance. If identification is uncertain, stop without deletion. Refunds after failed delivery are outside this test.

## Issues in version 0.0.1

Include fixes for the issues in `logs/error.log` from 2026-12-26 with SSM 4K and ESS 4K active together. After removing the keyboard, check the remaining handlers by function as line numbers will change.

| Observation | Requirement |
|---|---|
| 35 instances of `Wrong scope for trigger 'has_starbase_size'` | In `rbg_ssm_target` determine the selection type first. For fleets and ships verify the exact station link following the ESS Bureau example. Call `rbg_ssm_own_base` with the size check only in starbase scope. Also test direct base selection and selection through the system |
| Unset `rbg_ssm_count` and `rbg_ssm_d_end` | Prevent reads of missing values on opening and refresh. Test an empty list, record 01 and the five-row boundary. Verify how the engine handles zero values |
| Scrollbars without backgrounds on `rbg_ssm_catalog_rows_0` and `rbg_ssm_catalog_rows_1` | Correct the scroll container layout. Preserve access to both catalogs and avoid covering controls |

## Build checks

- Update the [tool](../../Instruments/RBG_SSM/README_EN.md) and `--4k` checks. Process game inputs through the shared parser. Repeat the build from a clean directory under `TMP/RBG_SSM/4k/`. Compare with the distribution. Retain the `rbg_ssm_` and `rbg_ssm_4k_` prefixes, English code, RU and EN localization and glossary rules.
- Check both paths from hull and section to design, event registration, cost and time fields, absence of manual charges, button bindings and absence of keyboard code in 4K. Compare the window with ESS 4K outside the insertions. Preserve the Bureau, technical upgrade guard, grids, scrolling and a maximum scripted effect call depth of four.
- Model zero, one and multiple matches, repeated grants, independent checkboxes, discarded changes, both loadouts on both numbers, blocked purchase for empty and unsupported records, occupied rows, foreign bases, regular platforms and repeated events. Retain ordering, counts and the 100-entry boundary checks for 10 records. The standard build must pass its existing checks with its distribution unchanged.
- During implementation update 4K instructions, changelog and affected vanilla objects in both languages. Separate model results from in-game checks.

## In-game procedure

1. Use a copy of a single-player save with ESS 4K at 100% game UI scale. Prepare two owned bases with empty rows, platform capacity and resources. Check the window at 3840 × 2400 and 3840 × 2160, the Bureau, slot 11 and scroll areas. Record initial equipment, level, auto-generation state, price, time and modifiers. Exclude extreme construction speed bonuses.
2. Run Check designs twice. Count designs and confirm their equipment cannot be edited. Compare numbers 01 and 02 at both bases and after reloading. Test duplicates and the effects of auto-generation on separate save copies.
3. Save 01 with a single shipyard and the checkbox on, 02 with a single crew quarters building and the checkbox off. Both bases should offer only 01. Discard a checkbox change, then save the opposite combination and reload. Only 02 should appear. Check both off and both on. The queue and resources remain unchanged until purchase.
4. With both boxes checked, buy 01 at the first base and 02 at the second. Check one order per base, names, charges and durations. Switch the selected base and record. Reload mid-construction. Check single delivery, removal of service instances and preservation of designs. Optionally check whether the order remains after clearing its checkbox.
5. On a copy with empty rows swap the loadouts of 01 and 02 and repeat the purchases. Keep the owner and loadout unchanged until completion. Test blocked purchases with a busy row, including a pending order, and with a five-entry template. Build a regular platform and verify that it remains. Check 03–10 and the latest `error.log`, including absence of `Max effects post init recursive depth` for SSM.

## Assessing the result

Record “confirmed”, “failed” or “untested” separately for each stage. Assess duplicate-free grants, display in the list before construction, actual hiding, queue name, base and loadout selection, single delivery, instance removal and resolution of logged issues. Where the engine imposes limits, identify the exact failure point and continue independent checks. Restoring the keyboard or using other workarounds requires separate approval.
