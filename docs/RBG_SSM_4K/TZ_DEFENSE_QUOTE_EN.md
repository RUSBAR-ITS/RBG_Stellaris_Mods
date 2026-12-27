# RBG_SSM_4K 0.1.5 — defense capacity, price and duration

## Contents

- [Goal](#goal)
- [Station capacity](#station-capacity)
- [Price and duration](#price-and-duration)
- [Checks](#checks)

**Approved** · [Русский](TZ_DEFENSE_QUOTE_RU.md) · [Editor](TZ_DEFENSE_LAYOUT_EN.md) · [Research](DEFENSE_ORDERS_EN.md)

## Goal

In Stellaris `v4.6.*` show outstanding quantities, usage before and after construction, station capacity, costs by resource and duration for all ten templates. Include only eligible missing units of the exact designs. Retain 0.1.4 names and functioning counters. Check both the draft and the saved tooltip. Indicate each estimate's completeness independently. An unavailable price must not hide duration or capacity.

The test build does not charge for or construct defenses. Separate equipment and defense prices for mixed templates. Show a complete total only when every part is available. Keep the purchase rules for equipment-only templates.

## Station capacity

Version 0.1.4 excludes empty stations through `rbg_ssm_4k_df_used > 0`. On an occupied base a discrepancy of 0.5 slots or more with the native usage fraction hides the estimate. No SSM errors were found after the December 26 launch at 21:23. The player reports usage but no limit at other bases. The log does not expose individual modifiers.

In Stellaris 4.6.2 the capacity write at `0x8C4796` rounds positive fractions up. At `0x1BFAC70` the `used_defense_platform_capacity_percent` trigger adds occupied slots and construction reservations before dividing by the limit. Addresses are RVAs for the [analyzed build](../RBG_SSM/RESEARCH_PLATFORM_DESIGN_EN.md). Zero usage cannot identify a limit. Dividing built units by the fraction is unreliable with queued orders.

Estimate capacity independently of existing units. Check owner and station ship values of `starbase_defense_platform_capacity_add` and `starbase_defense_platform_capacity_mult`. Compare against the base level, installed modules and buildings. Where ship readings omit local sources, derive those from game definitions using the shared parser profile. Avoid double counting. Apply `ceiling` to positive results. Use the fraction for validation. Mark an unverified estimate with “≈”. On mismatch show the reason and available values. Do not claim guaranteed free slots when the reservation is unknown.

Include modifier values, the base contribution, estimated limit and native fraction in a test tooltip. Do not spawn temporary defenses or modify the station.

## Price and duration

Use missing quantities to calculate base days and required progress with class, size and applicable station modifiers. Check `military_station_small` and `ion_cannon` separately. Handle stopped construction without division by zero. Distinguish total work from actual completion dates until calendar rounding is verified.

Investigate the full pre-payment design price including hull, sections, repeated components, discounts and every resource. Check values accessible from `design`, `ship` and `ship_growth_stage` on two designs of one size and a cannon. `ship_size_cost_resource_percent` gives a resource fraction. That fraction and the `has_component` predicate alone cannot recover absolute costs.

**Price acceptance.** Compare each resource with a native order. If the total cannot be obtained, report unavailability explicitly and present a separate solution for review. Price remains unresolved in that case. Do not substitute zero, averages, hardcoded names or save-specific prices. No external programs, automatic in-game save reads or component overrides without a separate decision.

## Checks

Reference data comes from `TEST.sav` dated 2210.06.17. These are test examples. The shipping mod must not check particular third-party policies or save object identifiers.

- Hamkad. No defenses and an empty queue. Estimated capacity `(15 + 5) × (1 + 10 + 0.5) = 230`. The screenshot includes 7 cannons. Its 87 slots correspond to 31 platforms and 7 cannons. The sixth name is hidden.
- Deneb. The base has 90 platforms and 8 cannons, with an empty queue. Estimated capacity `(15 + 5 + 10 × 2 + 8) × (1 + 10 + 0.5) = 552`. Check the [example](DEFENSE_ORDERS_EN.md) with targets 13 and 10 and usage 154 → 173.
- Sources. The `starbase_citadel` level, `ap_eternal_vigilance` perk, `tr_unyielding_finish` tradition, `archaeo_rampart` modules and `defense_grid` building. This campaign uses `tass_policy_cheat_defense_cap_4`. Both limits require comparison against the native panel.
- The player's 397 orders at five other bases contain 13 designs. With a speed bonus of 3200, `progress_needed` is 0.01874 for a platform and 0.14995 for a cannon. Check `60 / 3201` and `480 / 3201` truncated to five decimal places per order. Also test without the bonus.
- Compare empty and occupied queues. Check fractional limits, insufficient space, missing samples, design changes, double-count prevention and all ten slots. Verify both variants, compare the 4K trial with the distribution and update the 4K launcher descriptor without changing playsets. The player checks both stations, native prices, duration and the fresh log after restarting.
