# RBG_SSM_4K_REF — platform alloy price table

## Contents

- [Research goal](#research-goal)
- [Table generation](#table-generation)
- [In-game price selection](#in-game-price-selection)
- [Reference example](#reference-example)
- [Checks and deliverables](#checks-and-deliverables)

[Русский](TZ_PLATFORM_ALLOYS_RU.md) · **Approved research specification** · Stellaris `v4.6.*`

## Research goal

Determine whether a compact list of precomputed prices can replace the loadout search in the SSM 4K 0.4.0 game scripts while preserving exact results. The study covers the base alloy cost of **one standard mechanical defense platform** `military_station_small` before discounts and quantity multiplication. The [platform pricing rules](../RBG_SSM_4K/TZ_PLATFORM_TECH_PRICE_EN.md#unit-price) define the reference calculation.

This stage produces a trial table and a report. The SSM 4K and REF releases stay unchanged. Soviet sections, ion cannons, other resources, station modifiers, orders and interface updates are outside the study.

## Table generation

1. At build time, use the [existing component analysis](../../Instruments/RBG_SSM/platform_parts.py) and shared parser to read sections, slots, technologies, costs and power. Apply the mod's build rules. Regenerate and verify the table when source definitions or rules change. Unlocks during a campaign only affect row selection.
2. For each possible result, determine which unlocks make that **whole platform** cost attainable. Account for both sections, repeated and mixed components, mandatory systems, the reactor, boosters and a nonnegative power balance. Include both component and section requirements. A direct grant of a later technology does not imply ownership of earlier technologies.
3. Round the total up to a multiple of 50. Group alternatives with equal rounded prices. Combine joint requirements with `AND` and alternatives with `OR`. Factor out common conditions and remove redundant checks only when the result stays identical for every set of unlocks.
4. Sort the rows by descending price. A row may also match a more expensive loadout if an earlier row already covers it. Verify equivalence of the entire sequence under first-match selection.

## In-game price selection

Emit only `has_technology` checks, their logical combinations and precomputed amounts in the trial game script. Assign the rate on the first match and stop. Perform slot calculations, power checks, maximization and rounding at build time. Preserve the unavailable state when no feasible platform exists. The cheapest rate applies only when a feasible loadout is guaranteed.

## Reference example

Each combination of four technologies was added to the [starting set](../../Instruments/RBG_SSM/check_price.py#L134). The table uses A = `tech_lasers_2`, B = `tech_ship_armor_2`, C = `tech_mass_drivers_2`, D = `tech_shields_2`.

| Condition in order | Alloys per platform | Sets matching this row first |
|---|---:|---:|
| `(A OR C) AND (B OR D)` | 600 | 9 |
| `A OR B OR C OR D` | 550 | 6 |
| Otherwise with this starting set | 500 | 1 |

With 4.6.2 data, all 16 results matched both the model running the 0.4.0 scripts and the [independent slot calculation](../../Instruments/RBG_SSM/check_price.py#L20). The two compound conditions cover this example only. See the separate [full catalog results](RESEARCH_PLATFORM_ALLOYS_EN.md).

## Checks and deliverables

1. Compare price selection and availability against 0.4.0. Also compare feasible loadout prices against the independent calculation. Repeat the example above and check missing reactors, partial unlocks, different sections and boosters, power limits and rounding boundaries. Expect 2,300 alloys for the [4.6.2 snapshot](../../Instruments/RBG_SSM/tests/fixtures/platform_4_6_2.json) and 2,350 after adding `tech_dark_matter_power_core`.
2. Justify coverage of the conditions and each simplification. Identify exhaustive checks and sampled cases separately. For any mismatch, report the technology set, the matching row and both amounts. Do not use approximate prices.
3. Compare the number of prices, script size in bytes, occurrences of `has_technology` and modeled checks during selection with the current standard platform alloy calculation. Distinguish compound conditions from individual technology checks. Report the longest tested path separately. These counts do not measure Stellaris runtime.
4. Store trial outputs in `TMP/RBG_SSM_4K_REF/`. If the full calculation or table size proves impractical, describe the limitation and report the available estimates. Integration and in-game testing belong to a later stage.
