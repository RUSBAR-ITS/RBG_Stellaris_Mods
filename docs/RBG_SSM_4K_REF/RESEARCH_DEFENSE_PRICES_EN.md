# RBG_SSM_4K_REF — updating defense prices after research

## Contents

- [Current formula](#current-formula)
- [Dependencies](#dependencies)
- [Model checks](#model-checks)
- [Research direction](#research-direction)
- [Manual design prices](#manual-design-prices)

[Русский](RESEARCH_DEFENSE_PRICES_RU.md) · Study of SSM 4K 0.4.0 for Stellaris 4.6.2. Pricing is outside the scope of the [catalog specification](TZ_DEFENSE_CATALOG_EN.md).

## Current formula

An empire stores two base prices across ten resources, one per platform and one per ion cannon. All designs of the same type share a rate. For each resource, the [generator](../../Instruments/RBG_SSM/platform_price.py#L234) finds the most expensive feasible combination of unlocked components subject to slot and power limits. Different resources may reach their maxima in different loadouts. The resulting rate can therefore differ from the price of a specific design in the ship designer.

Rounding applies per unit. Platform dark matter uses [separate additions](../RBG_SSM_4K/TZ_PLATFORM_TECH_PRICE_EN.md). Cannons require `tech_titans`. Researching `rb_st_soviet_technology` switches both rates to the [Soviet rules](../RBG_SSM_4K/TZ_REFINEMENTS_EN.md). The [station calculation](../../Instruments/RBG_SSM/defense.py#L363) applies modifiers per type and resource and multiplies each rate by the missing quantity.

| Save | Relevant technologies unlocked out of 116 | Alloys per platform | Alloys per cannon |
|---|---:|---:|---:|
| `REF-NAME-BEFORE` | 58 | 2,600 | Unavailable |
| `REF-STALE-EDIT` | 84 | 3,500 | 6,400 |

In both saves the model reproduced all 20 stored amounts and both readiness flags from the unlocked technologies. The table shows only alloys before discounts.

## Dependencies

The [load and research events](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_platform.txt) run a [full recalculation](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_4k_platform.txt#L30189). The research event filters for 116 technologies. [Opening the editor](../../RBG_SSM_4K/mod/common/scripted_effects/rbg_ssm_editor.txt#L18) reuses available rates. [Recalculate](../../RBG_SSM_4K/mod/common/button_effects/rbg_ssm_editor.txt#L82) forces a refresh of both rates.

For each defense type and resource, the model collected `has_technology` checks from the calculation and shared `price_part_*` blocks. It also accounted for reactors, cannon availability, section mode and platform dark matter. In each mode, 96 of the 116 technologies affect at most four of the twenty amounts. For example, `tech_lasers_5` affects platform alloys and rare crystals. A new reactor can change the feasible loadouts for many resources at once.

## Model checks

The [Draft model](../../Instruments/RBG_SSM/check.py#L695) ran the shipped scripts in memory. Each case compared a full calculation with a variant that reused prior values for unaffected blocks. The counts cover calls to `check_variable`, `check_variable_arithmetic`, `has_technology` and `is_variable_set`. They exclude the cost of selecting blocks to update and do not measure Stellaris runtime.

| Set | Runs | Full calculation | Selective calculation | Reduction in checks |
|---|---:|---:|---:|---:|
| Standard sections | 116 | 833,352 | 428,465 | 48.6% |
| Soviet sections | 116 | 680,985 | 322,898 | 52.6% |

The baseline used the [fixture](../../Instruments/RBG_SSM/tests/fixtures/platform_4_6_2.json) plus `tech_titans` and `tech_archaeo_titan_beam`. The second set added `rb_st_soviet_technology`. Each of the 116 technologies was removed from the starting set and then granted individually. Switching to Soviet sections triggered a full calculation.

All 232 comparisons matched. A further 96 checks matched for batches of 2, 4, 10 or 25 technologies, with 24 runs per size and a shared random seed of 462. Moving between the two saved technology sets changed 26 technologies and required all calculation blocks.

## Research direction

The [platform alloy price table specification](TZ_PLATFORM_ALLOYS_EN.md) calls for calculating whole platform prices, combining logical conditions and sorting rates in descending order at build time. In the game, select the first matching rate based on unlocked technologies. See the separate [research results](RESEARCH_PLATFORM_ALLOYS_EN.md).

The figures above concern the earlier proposal for selective updates. It would compare sets of unlocks, update each affected amount once and retain full calculation on load, when reliable rates are missing, on a section mode switch and on manual refresh. The costs of storing and comparing unlocks were not measured.

## Manual design prices

**Agreed rule.** The player enters the base price of one defense platform or ion cannon before discounts. This price is independent of the station. The order calculation applies the selected station's modifiers once.

In the [approved price panel specification](TZ_MANUAL_PRICE_EN.md) the player selects a resource by icon and changes its amount with a shared row of buttons. The player rounds fractional base costs up per unit. The digit entry and fractional amounts below belong to an earlier arithmetic check. Its totals may differ from the rounded totals.

The [SSM interface](../../RBG_SSM/mod/interface/starbase_view.gui#L1715) has [separate digit buttons](../../RBG_SSM/mod/common/button_effects/rbg_ssm_editor.txt#L829). To enter a number, each press multiplies the current value by 10 and adds the digit. The model checked ten actions and scaling by the number of decimal places. Reading arbitrary text from an input field and in-game keyboard behavior remain unverified.

For the [Deneb example](../RBG_SSM_4K/RESEARCH_DEFENSE_COST_EN.md) in `TEST.sav` dated 2210.06.17, six nonzero platform amounts and five cannon amounts matched the queue with factors of 0.90 and 1. Three platforms and two cannons total 17,686.8 alloys and 69.922 exotic gases. These factors apply only to this example. The current [order calculation](../../Instruments/RBG_SSM/defense.py#L363) uses two shared rates. Manual prices require counting missing units by revision.

In game, locate the base price of 2,324 alloys for Admiral Ushakov. Enter 2,324. Use the queued amount of 2,091.6 only to verify the discounted result. Check the precision of fractional resource values as well. Release files are unchanged.
