# RBG_SSM_4K — defenses in a shared starbase template

## Contents

- [Player decisions](#player-decisions)
- [Reference case](#reference-case)
- [Available Stellaris features](#available-stellaris-features)
- [Proposed test](#proposed-test)

**Research and proposal for discussion** · [Русский](DEFENSE_ORDERS_RU.md) · [Ten-slot specification](TZ_ALL_SLOTS_EN.md) · [Editor specification](TZ_DEFENSE_EDITOR_EN.md) · [Capacity, price and duration](TZ_DEFENSE_QUOTE_EN.md)

## Player decisions

After enabling purchases for all ten slots, add defense platforms and ion cannons to each template. One template may contain equipment, defenses or both. The **300** limit applies only to modules and buildings. The selected starbase's capacity limits defenses. Other station types come later.

The player chooses a **specific design** and sets a target count. Matching by name or hull type alone is insufficient. Group duplicates into one row. Exclude foreign designs and SSM service hulls from the catalog. Existing units of other designs remain in place and do not count towards the target. Show target, built and remaining quantities for each group. Calculate equipment and defenses separately, then combine the adjusted results for each kind of work.

## Reference case

Read the unmodified `TEST.sav` dated 2210.06.17, Stellaris 4.6.2. Deneb's fleet contained the station, 90 platforms of 12 designs and 8 cannons of one design. Capacity used was 90 + 8 × 8 = **154**. The player's 397 orders of type `buildable_defense_platform` across five bases featured 13 designs. Marshal Govorov cost 1,868.4 alloys per unit and Admiral Makarov cost 2,532.6. Both use the same hull.

| Design | Target | Built | Build | Additional capacity | Alloys per unit in queue |
|---|---:|---:|---:|---:|---:|
| Admiral Ushakov | 13 | 10 | 3 | 3 | 2,091.6 |
| Nikolai Basov | 10 | 8 | 2 | 16 | 5,706 |

At the observed queue prices the order would require 17,686.8 alloys, 69.922 exotic gases, 74.2 rare crystals, 23.5 living metal, 23.5 Zro and 5.0652 volatile motes. Used capacity would rise from 154 to 173. Unmodified sequential construction time would be 3 × 60 + 2 × 480 = **1,140 days**. These values are for comparison. Other queues cannot determine the price at Deneb. The mod does not read saves or hardcode these prices.

## Available Stellaris features

Checked the installed 4.6.2 game files and `logs/script_documentation/`. The identifiers below apply to that version.

| Object | Rule | Source |
|---|---|---|
| `military_station_small` | 1 capacity, 60 base days, `ships` category | `common/ship_sizes/00_ship_sizes.txt`, `common/scripted_variables/03_scripted_variables_ships.txt` |
| `ion_cannon` | 8 capacity, 480 base days, hull category `starbases`, 1,000 alloys for the hull plus equipment. Requires a Citadel at a regular starbase | `common/ship_sizes/00_starbases.txt`, `common/scripted_variables/03_scripted_variables_ships.txt` |
| Sections and components | `ship_sections` and `ship_components` have the parent `ships`. Verify how `starbase_defenses_build` and `ship_military_station_small` apply to a real order. This file specifies an upkeep modifier for `ship_ion_cannon` | `common/economic_categories/00_common_categories.txt` |
| Modifiers | Check `shipclass_military_station_build_cost_mult`, `starbase_defenses_build_cost_mult`, `ship_military_station_small_cost_mult` and resource adjustments. For progress test `shipclass_military_station_build_speed_mult`, `shipsize_military_station_small_build_speed_mult`, `shipsize_ion_cannon_build_speed_mult`. The presence of a modifier in the log does not establish that it applies to the entire price or to every defense type | `modifiers.log` |
| Resources | Native orders include `volatile_motes` and `sr_living_metal`. Both are absent from the six equipment resources. Check for other possible resources | [Generator profile](../../Instruments/RBG_SSM/profile.json) |
| Design selection | `every_owned_design`, `is_ship_size`, switching from a ship to `design` and reference comparison. The [DPM_EXP test](../DPM_EXP/CHANGELOG_EN.md#version-002) confirmed two references in a save. Test persistence after editing | `effects.log`, `triggers.log`, `scopes.log` |
| Creation and capacity | `create_ship` accepts a design reference at a starbase. `used_defense_platform_capacity_percent` returns a fraction. Verify the exact modified limit and how queues affect free capacity | `effects.log`, `triggers.log`, `modifiers.log` |

**Open issue — design cost.** The trigger list shows no direct way to read full resource costs from a `design` scope. The `ship_size_cost_resource_percent` trigger returns a fraction and supports `ship` and `ship_growth_stage`. The `has_component` check alone does not count repeated components. The sample save uses sections from `RB_ST` among others. A vanilla hull estimate would omit sections and weapons. A stored price in `construction` demonstrates that the engine prices the order. Script access to the price before payment remains unverified.

**0.1.5 price check.** Reviewed triggers, effects, scope links and localization commands under `logs/script_documentation/` for Stellaris 4.6.2. No numeric price query or per-slot iterator was found for `design`. Both `ship` and `ship_growth_stage` support `has_component` and `ship_size_cost_resource_percent`. The listed `GetCost` command belongs to leaders. In `TEST.sav`, Admiral Ushakov has 89 installed components of 11 types, Admiral Makarov has 89 of 11 types, and Nikolai Basov has 57 of 10 types. The two platforms share a hull but cost 2,091.6 and 2,532.6 alloys per design respectively. The cannon costs 5,706 alloys. One Ushakov has 20 `REACTOR_BOOSTER_3` components. A presence test cannot supply this count. The build has no defense price or payment. A proposed follow-up is to check whether a script can submit a specific design to the native queue for engine pricing. This route remains unconfirmed.

**[Native menu and pre-order price check](RESEARCH_DEFENSE_COST_EN.md).** The list entry and tooltip call the same price calculation. No game script access to this function was found. The resource totals for 13 designs were reproduced on two dates of the same campaign.

## Proposed test

1. Open [both defense catalogs](TZ_DEFENSE_LAYOUT_EN.md) and check the [order tooltip](TZ_DEFENSE_EDITOR_EN.md#order-tooltip). Test selecting two distinct designs of one hull type, storing the references, reloading, renaming, revising and deleting a design. Warn and request reselection if the link becomes ambiguous or unavailable.
2. Match only the selected base's defenses to designs. Check queues and upgrades separately. The example should fit with 19 free capacity. At 18 the proposal is to block the entire order before payment. Check the temporary service hull and its removal. At an insufficient starbase level, propose skipping cannons with an explanation while retaining remaining work.
3. First check access to the native cost and duration of a particular design before purchase, or whether the engine can queue that design with native payment. Compare two differently priced platforms and one cannon, two bases, discounts, speed bonuses and all resources. Exclude approximate charges and free grants from the working build.
4. Check installation into the starbase fleet, doctrines from `on_ship_built`, capacity, save and reopen. Test a mixed order, insufficient resources, cancellation and a design change after payment. No component may be charged twice.
5. After the experiment agree on payment and completion for mixed orders, design changes and existing queue entries. This document records requirements and test options. Defense implementation is outside version 0.1.1.
