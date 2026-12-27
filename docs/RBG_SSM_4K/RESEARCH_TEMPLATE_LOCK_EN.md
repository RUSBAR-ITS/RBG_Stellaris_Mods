# RBG_SSM_4K — identifying a template in use

## Contents

- [Conclusion](#conclusion)
- [Template number in saves](#template-number-in-saves)
- [Ship designer check](#ship-designer-check)
- [Queue events](#queue-events)
- [Tracking with a refundable reserve](#tracking-with-a-refundable-reserve)
- [Model checks](#model-checks)
- [Proposed in-game trial](#proposed-in-game-trial)

[Русский](RESEARCH_TEMPLATE_LOCK_RU.md) · [Lock requirements](TZ_REFINEMENTS_EN.md#template-lock) · [Native queue](RESEARCH_DEFENSE_QUEUE_EN.md)

## Conclusion

In Stellaris 4.6.2 the ship designer checks whether a particular design is under construction. No script access to that result was found for SSM 4K. A paid defense order lacks the pair of scripted queue and cancellation callbacks available to modules and buildings. The existing completion callback identifies the number too late to lock editing.

In [trial 0.2.1](TZ_021_EN.md) each empire has separate refundable reserves for slots 01 and 02. The player confirmed that ordering a template blocked edits. They also saw technical resources in several tooltips. After testing, the player accepted a visible reserve with a [dedicated icon](TZ_RESERVE_UI_EN.md#artwork-and-labels) in tooltips. Expansion to 03–10 is on hold. Version 0.2.0 has no lock.

The [hull generator](../../Instruments/RBG_SSM/orders.py) adds one technical unit to the native `resources.cost` field. SSM summaries list gameplay resources only. The [reserve definitions](../../Instruments/RBG_SSM/reserve.py) already disable trading and visibility, and the names are empty. Suppressing condition text via `hidden_trigger` does not filter the [native price](RESEARCH_DEFENSE_QUEUE_EN.md). The 2026-12-27 log recorded four missing resource icons and sixteen missing modifier icons during loading, before the editor opened. Fixing these messages alone cannot hide a quantity.

In 0.2.1 both initialization lines in `game.log` end at `owner=`. Substitutions in the scripted effect in `reserve.py` lack the escaping used by the game's `common/scripted_effects/00_scripted_effects.txt` and the SSM delivery diagnostics. The exact balance, refunds and unlocking after the last order still require verification. The [0.2.2 specification](TZ_RESERVE_UI_EN.md) describes the test.

## Template number in saves

The proposal to hide the reserve by charging a fraction was rejected before implementation. The charge stays at one whole unit per order.

SSM represents an order of any composition as a single `buildable_defense_platform` item. In a save, follow `construction.item_mgr.items` through `ship_design_implementation.design` to `ship_design` and read `ship_size` in `growth_stages`. The sizes `rbg_ssm_template_01` … `rbg_ssm_template_10` uniquely identify the number. The payer is recorded in `paying_country` and the base in `starbase`. The queue's `items` list provides a reverse membership check.

Ten files from one campaign yielded 4 088 entries including repeated observations across dates. There were 572 distinct item, design and base ID combinations. The queue and design were verified for each entry. All items were paid by country 0 and belonged to `military_station_small` or `ion_cannon`. None were active SSM orders.

| Save | Defense items |
|---|---:|
| March and April 2210 autosaves | 376 and 337 |
| `GAME.sav` | 521 |
| May and June 2210 autosaves | 473 and 413 |
| `TEST.sav`, `TEST-1.sav`, `TEST-2.sav`, `TEST-3.sav` | 397 each |
| July 2210 autosave | 380 |

In `TEST-3.sav` country 0 owns designs 16784163 and 16784165 for slots 01 and 02. Both are in the catalog with no pending SSM orders. The IDs are specific to that snapshot. Saves are useful for verification. The game must determine the lock on its own while paused.

## Ship designer check

Checked the installed `stellaris.exe` with SHA-256 `051e30fd356609ce7ab3c9ec51d0a6a3227b46613c8e1664c0dbc4ad170f598a`. Addresses are image-relative offsets specific to this build. All game files were read only.

- The `DESIGN_IS_BUILDING` key occurs in 0x7F2490 and 0x7F2A60. The latter iterates queue items and compares the design ID. Direct calls to the former were found at 0x11D3C62, 0x1ED0025 and 0x1ED0750. The first two are associated with design removal and save checks. The script documentation lists no equivalent query.
- `has_existing_ship_design` and `count_owned_design` check the catalog. `count_owned_ship` and `count_used_naval_cap` work with existing ships. `is_constructing` checks a construction ship's task. The files in `logs/script_documentation` list no scope link from a base or design to a production item.
- `used_defense_platform_capacity_percent` gives the overall occupied fraction. Service hulls 01 and 02 each use one slot. At one base an order for 01, an order for 02 and an ordinary platform can produce the same change. The local `events/aums_build_events.txt` from [Auto Construction Collection](https://steamcommunity.com/sharedfiles/filedetails/?id=3827225380) uses that fraction to fill available capacity. The 自动防御平台 mod also checks the total fraction in `common/scripted_effects/adp_effects.txt`.
- The categories `rbg_ssm_4k_order_01` … `rbg_ssm_4k_order_10` separate costs. The `resource_expenses_compare` query at 0x1BA0C16 and 0x1B691E0 reads a country's expense by resource and category. It returns no pending order status. The `ship_of_size_limits` definitions set ownership limits. No script trigger for counting paid items by number was found.

## Queue events

After calculating and charging the order through 0x89E6AE, the game calls method 0x30 at 0x89E6BD. The manual cancellation command goes through 0xBDCBAC to 0x89E040. Method 0x38 at 0x89E0B2 precedes the refund call at 0x89E0B8. Item types were verified through method 0x80.

| Type | Method table | Insertion 0x30 | Cancellation 0x38 |
|---|---|---|---|
| `buildable_starbase_building` | 0x2532E38 | 0x9D9990, `on_queued` | 0x9D9DF0, `on_unqueued` |
| `buildable_starbase_module` | 0x2532EE8 | 0x9DBAC0, `on_queued` | 0x9DBF10, `on_unqueued` |
| `buildable_defense_platform` | 0x2599030 | 0xC17940, shared design processing | 0x1726A0, immediate return |

In the ship size reader at 0xE469D0 the keys `on_queued`, `on_unqueued`, `on_build_queued` and `on_build_unqueued` reach the default branch at 0xE48A4F. For comparison, `potential_construction` and `possible_construction` lead to 0xE47E99 and 0xE47EB3. The file `common/megastructures/14_hyper_relay.txt` contains two callbacks for Hyper Relay construction. Moving these keys to a hull definition does not provide the event.

The game dispatches `on_ship_order` in `fleet_orders.cpp` and `on_building_queued` and `on_building_unqueued` in `planet_buildables.cpp`. The defense completion path at 0xC18AF0 uses `on_ship_built` at 0xC19153. SSM event `rbg_ssm_4k.1` already distinguishes template numbers and checks the `rbg_ssm_4k_processed` flag before delivery. Opening the list or checking build eligibility does not confirm payment.

## Tracking with a refundable reserve

At 0x89F3E0 the payment operation passes the item's resource array at offset 0x38 to 0x8E1B00. For manual cancellation, 0x89F420 reads the payer at offset 0x24 and passes the same array via 0x89F496 to 0x8E1D70. This operation follows the cancellation callback. That makes the following approach worth testing.

1. Give each number a dedicated technical resource with no production, exchange or trade. Issue a fixed stockpile once per empire. Never replenish it on load or recalculation.
2. Include exactly one unit of that resource in the service hull's cost regardless of component count or discounts. Preserve normal costs and duration. Do not mark anything before payment.
3. Use `resource_stockpile_compare` to check for a balance below the starting amount when displaying the editor and again before writing. Keep existing eligibility rules for further orders of the same number at other bases.
4. Leave manual cancellation refunds to the game. On completion, return one unit through `add_resource` to the original payer exactly once, including rejected installations. Ownership changes and base loss need separate checks. Never credit another owner.

With a test stock of 3, two purchases of 01 at separate bases leave 1. Cancelling the first restores 2 and the number stays locked. Completing the second restores 3 and releases it. Slot 02 stays unchanged. The number 3 is for the trial only. A production reserve must accommodate all valid simultaneous orders.

This tracks use of a number within an empire. It cannot identify the base or store the paid contents by itself. In 0.2.0 opening the editor and refreshing prices call `rbg_ssm_4k_quote`. Separately check that viewing and recalculation preserve the data required by `rbg_ssm_4k_same_plan` and delivery.

## Model checks

The model uses two empires with three bases each. Each base can be empty, have an ordinary platform, template 01 or template 02. All 4 096 combinations were checked across 18 432 insertions, 18 432 cancellations and 18 432 completions. In all 55 296 transitions the stock comparison produced the same lock as directly searching for the number by owner. The model assumes an exact debit and a single return. It does not test how the game handles a technical resource.

## Proposed in-game trial

After approval, prepare a separate diagnostic build for slots 01 and 02. Keep the linked 0.2.0 build available. The player performs in-game checks on a copy of a single-player campaign.

- Hovering, an idle editor and rejected orders must leave the balance unchanged. A successful purchase while paused must reduce it by 1 immediately. Check waiting behind another task and both ways of ending an order after work starts.
- Order 01 at two bases and 02 at a third. Test an unrelated ordinary platform, different cancellation sequences, completion and saving and reloading between operations. Compare balances against the payer, design type and resources of each item in the save.
- Check free construction, discounts, destruction and transfer of the base, rejected installations and duplicate returns. Compare normal prices, duration and delivery against the baseline. In 0.2.2 the reserve icon with amount 1 is allowed in order tooltips. Verify that reserves stay out of the economy and market.
- If results diverge, a hidden limit appears, an extra unit is charged or a lock persists, stop rollout and discuss the result. Do not introduce a blanket lock on all numbers.
