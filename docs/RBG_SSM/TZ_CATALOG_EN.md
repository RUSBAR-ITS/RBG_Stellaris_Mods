# RBG_SSM_4K · Full equipment catalog and universal templates

## Contents

- [Test scope](#test-scope)
- [Design selection](#design-selection)
- [Scrolling](#scrolling)
- [Calculation for the selected starbase](#calculation-for-the-selected-starbase)
- [Cost and duration](#cost-and-duration)
  - [Selected starbase modifiers](#selected-starbase-modifiers)
  - [Cost by resource](#cost-by-resource)
  - [Duration and speed](#duration-and-speed)
  - [Passing totals to the queue](#passing-totals-to-the-queue)
- [Reference calculations](#reference-calculations)
- [Checks](#checks)

**Specification 0.0.13 · Approved** · [Русский](TZ_CATALOG_RU.md) · [General specification](TZ_EN.md#2-finding-available-modules-and-buildings) · [Vanilla data](RESEARCH_CATALOG_EN.md)

## Test scope

Build `RBG_SSM_4K` for `RBG_ESS_4K`, `supported_version="v4.6.*"`. The baseline is [test version 0.0.12](TZ_PLATFORM_DESIGN_EN.md#cost-and-duration-test-0012). Extend the equipment editor for regular starbases. Deployment on other station types and separate defense platform templates remain outside this iteration.

Retain ten numbered templates, a limit of 100 individual positions, one row per design, group order, repeatable design counters in the template and purchase menu visibility controls. Capacity does not restrict editing or saving. Templates omit the starbase level.

## Design selection

1. The generator in `Instruments/RBG_SSM/` requests data from `Instruments/Stellaris_Parser/` for `common/starbase_modules/` and `common/starbase_buildings/`, including expanded `inline_script` calls, cost and duration variables, categories and relevant localization data. Keep the rules and profile with the generator. Store intermediate JSON in `TMP/RBG_SSM/`. Ship no copies of vanilla definitions.
2. Process all 251 definitions in Stellaris 4.6.2. Regular files contain 22 modules and 55 buildings. The other 174 designs require specialized stations. Derive the slot type and stable identifier from the definition. Use vanilla icons and name keys, including conditional variants. Keep designs with identical labels distinct.
3. Evaluate the full `potential` in the context of the selected starbase and its owner. Show a design when the result is true. Recalculate on opening, switching bases and refreshing data. Apply the system conditions in that block for the Shipyard, Beastport and Trader Proxy Office. For a Shipyard, check the regular `beastport`, including construction in the system. The distinct `orbital_ring_beastport` does not conflict.
4. Keep `possible`, occupied slots and resource balances out of the catalog filter. Switching bases keeps saved groups intact. For an unavailable group retain its name, target, reason, removal and reordering. Allow increments only for eligible repeatable designs within both their own and the template limits.

## Scrolling

Each of the four lists gets its own visible vertical scrollbar with a draggable thumb on overflow. These lists are modules, buildings, template composition and the construction preview. Use the ESS 4K containers as reference with `clipping = yes`, `verticalScrollbar = "right_vertical_slider_thick"` and `smooth_scrolling = yes`.

The mouse wheel scrolls the list under the pointer. Hidden items leave no gaps or excess scroll range. Clamp the scroll offset to the list length after filtering and deletion. Keep headers, totals and save controls fixed. Retain row arrows for reordering groups. Remove paging and single-step navigation buttons from the composition list. Keep counters, controls and the final row clear of the scrollbar.

## Calculation for the selected starbase

1. Credit installed instances of each design. The candidate quantity is `max(target - installed, 0)`. Satisfied targets cost nothing. Retain existing equipment when matching the template.
2. For the remaining groups check owner and station eligibility, local conditions in `potential` and `possible`, conflicts and limits. When a **local condition** fails (for example, a missing nebula, enclave or suitable star), skip the group for this base only, display the reason and retain the target. The skipped group consumes no slots, resources or days and satisfies no dependencies.
3. Count installed equipment and eligible earlier groups. Retain rejection for incorrect order, such as a Fleet Academy placed before its required Shipyard. Enforce technology requirements, mutual exclusions, `empire_limit`, `starbase_limit` and busy queue checks. Give the specific reason for each rejection.
4. Check row capacity for the remaining construction. Reject the entire order if it cannot fit. Disable purchases when nothing remains to build. Preserve the existing append rule and warning about gaps. Show the target, installed count, planned quantity or skip reason for each group.
5. Check the calculation before payment. Block stale orders until refreshed. Recheck placement on completion and keep previously skipped designs out. For designs enabled for purchase, respect `abort_construction_trigger` and prevent missing or duplicate `on_finished` effects.

## Cost and duration

One equipment template combines modules and buildings in a single order. Use the [calculation above](#calculation-for-the-selected-starbase) to identify additions for the selected starbase. Include only eligible missing instances. For each group retain its quantity, unit cost by resource, economic category, slot type and base days. Show base and adjusted values separately.

### Selected starbase modifiers

| Work type | General cost modifier | Duration modifier | Speed modifier |
|---|---|---|---|
| Modules | `starbase_modules_cost_mult` | `starbase_module_build_time_mult` | `starbase_module_build_speed_mult` |
| Buildings | `starbase_buildings_cost_mult` | `starbase_building_build_time_mult` | `starbase_building_build_speed_mult` |

For costs use `resources.category` and [category inheritance](RESEARCH_CATALOG_EN.md#findings). The Trade Hub inherits the module discount through `sm_trading_hubs` and the Dimensional Shrine inherits the building discount through `sb_dimensional_shrines`. There is no general discount on `starbase_constructions`. The `starbase_outpost` condition on `starbases` does not apply to equipment. Select the duration and speed pair by the type of component being installed.

Test reading active values with `modifier:` or `export_modifier_to_variable`. The engine documentation for the latter lists `country` and `ship` without direct `starbase` support. Compare owner and station ship readings with manual construction at two bases of the same empire. Identify which bonuses are already included. Apply each bonus once. Express percentages as fractions in the formulas, with discounts taking a negative sign.

### Cost by resource

1. For each resource sum the `resources.cost` blocks applicable to one instance at this base. Exclude upkeep. Account for conditional charges such as the 25 rare crystal exemption for `origin_storm_chasers` on `storm_attraction_computer`.
2. Calculate the group cost per resource before rounding using `cost = quantity × unit_cost × (1 + category_mult + resource_mult)`. Choose `starbase_modules_<resource>_cost_mult` or `starbase_buildings_<resource>_cost_mult` by cost category. An absent modifier contributes zero.
3. Sum the results for each of the six resources used by regular starbases. Preserve fractional amounts pending verification of rounding order and discount caps in game. Zero totals must incur no charge. Insufficient funds for any required resource prevent the entire purchase.

### Duration and speed

Read the base duration of each group from `construction_days`. For a positive effective rate the calculation before game rounding is `days = quantity × construction_days × (1 + time_mult) / (1 + speed_mult)`. Sum sequential durations within each type and then across the order. Module speed bonuses do not accelerate buildings.

Use manual construction to determine where the game rounds partial days, the minimum duration and how it handles zero or negative speed. Avoid division when `1 + speed_mult <= 0`. Test bonus changes between calculation and purchase and expiry during construction separately. Agree on the rule for paid orders after the test.

### Passing totals to the queue

1. Start with design 01. Test the independent parentless category `rbg_ssm_4k_order_01` with `generate_add_modifiers = { cost }`. Pass absolute amounts at the selected base through the proposed modifiers below. Check that an empty base cost accepts additions, the old 50 alloys are excluded and recalculation clears unused resources.

| Resource | Modifier to test |
|---|---|
| Alloys | `rbg_ssm_4k_order_01_alloys_cost_add` |
| Minor artifacts | `rbg_ssm_4k_order_01_minor_artifacts_cost_add` |
| Zro | `rbg_ssm_4k_order_01_sr_zro_cost_add` |
| Rare crystals | `rbg_ssm_4k_order_01_rare_crystals_cost_add` |
| Dark matter | `rbg_ssm_4k_order_01_sr_dark_matter_cost_add` |
| Exotic gases | `rbg_ssm_4k_order_01_exotic_gases_cost_add` |

2. Test passing total duration through the local `shipsize_rbg_ssm_template_01_build_speed_mult`. With no external modifiers and a positive duration the starting formula for the current hull is `21600 / total_days - 1`. With external bonuses check work required and daily progress separately. Compensate for the effect of the temporary platform class on the equipment order, including `shipclass_military_station_build_speed_mult`. Defense platform discounts and speed bonuses must leave equipment totals unchanged. Regular platforms retain their own bonuses.
3. Refresh the calculation for this base if composition, conditions, discounts or speed change before payment. Compare the preview, menu price and time, actual charges and elapsed duration. The native queue charges once. Verify isolation from other templates and bases.
4. After verifying 01, extend the calculation to 02–10. The fixed control price in 0.0.12 is temporary. While transfer of a given composition remains unverified, show the estimate and explain the purchase restriction. New designs in satisfied or skipped groups do not prevent purchase.

[Two orders in 0.0.12](RESEARCH_PLATFORM_DESIGN_EN.md#two-orders-in-version-0012) confirm different alloy totals for a single design via a multiplier. Absolute amounts, other resources and adjusted duration still require verification.

## Reference calculations

Use an empty base with sufficient capacity. Apply a 45% discount on modules and 25% on buildings, with +100% module speed and +50% building speed. Discounts come from the [save analysis](RESEARCH_PLATFORM_DESIGN_EN.md#calculating-additions-from-the-save). Speed bonuses are example inputs. All other adjustments are zero.

| Group | Quantity | Base alloys | Discounted alloys | Base days | Adjusted days |
|---|---:|---:|---:|---:|---:|
| Shipyard | 10 | 500 | 275 | 1800 | 900 |
| Crew Quarters | 1 | 50 | 37.5 | 180 | 120 |
| Fleet Academy | 1 | 100 | 75 | 360 | 240 |
| **Total** | **12** | **650** | **387.5** | **2340** | **1260** |

In a separate example use one Zro Launcher Battery (`starbase_psionic_torpedo`) and one Crew Quarters. Give modules a 20% discount plus an extra 5% on Zro for modules alone. With base costs of 120 alloys and 100 Zro for the battery and 50 alloys for Crew Quarters, expect 146 alloys, 75 Zro and 360 days without speed bonuses. With the battery already installed, the order requires 50 alloys, 0 Zro and 180 days.

## Checks

- **Synthetic.** Build with a clean temporary directory. Check IDs, conditions, icons, localization, costs, categories and durations against the [inventory](RESEARCH_CATALOG_EN.md). Cover ten expanded definitions, the conditional Storm Attraction Array price and the extra resources of 18 regular designs. Check both languages, the four list layouts, the 100-position limit, order, limits, exclusions and payment restrictions. Use the reference calculations to test different rates, independent duration and speed adjustments, fractional amounts, conditional and zero charges and recalculation without accumulating bonuses.
- **Reference example.** At an eligible empty base with enough capacity, specify 10 Shipyards, Crew Quarters and a Nebula Refinery. Inside a nebula the unmodified estimate is 650 alloys, 2340 days, 10 modules and 2 buildings. Outside it is 550 alloys, 1980 days, 10 modules and 1 building. Returning to the nebula restores the refinery without editing the template.
- **In game, user.** Compare the catalog with the vanilla menu across technologies, owners, systems and Shipyard conflicts with Beastports. Test a shared saved template, all-skipped groups, repeat purchase, a single missing slot and the Fleet Academy dependency. Test long and short 4K lists, dragging to the final row, mouse wheel, switching bases at the end of a list, counters and reordering after scrolling. Compare purchase availability and actual charges with the permitted scenarios.
- **Economy in game, user.** Compare manual construction with a single order at two bases. Start without bonuses and then apply a discount, speed bonus and duration adjustment separately for each type. Repeat for a mixed order, with and without Zro costs, and with a separate platform bonus. Check rejection for one insufficient resource, a single charge and the completion date.
