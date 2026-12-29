# RBG_SSM_4K_REF — precomputed platform alloy prices

## Contents

- [Conclusion](#conclusion)
- [Building the conditions](#building-the-conditions)
- [Preserving the maximum](#preserving-the-maximum)
- [Price verification](#price-verification)
- [Size and check counts](#size-and-check-counts)
- [Reproduction](#reproduction)

[Русский](RESEARCH_PLATFORM_ALLOYS_RU.md) · [Approved specification](TZ_PLATFORM_ALLOYS_EN.md) · Stellaris 4.6.2 · SSM 4K 0.4.0

## Conclusion

The [key technology analysis](RESEARCH_KEY_TECHS_EN.md) shows when weapons, reactor and defenses determine the exact price. Four unlocks fully determine the effect of further research in `TEST.sav`.

The generator precomputed the full alloy cost of one standard mechanical platform. The table contains **55 prices from 400 to 3,100** in increments of 50. The trial script checks reactor availability and selects the first matching price in descending order. A missing reactor clears any previous quote. The table excludes discounts and platform counts.

Across 302 distinct technology sets, the model ran **80.2% fewer individual checks**. The files for this one resource took **4,951,698 bytes**, about 10.2 times the size of the comparable 0.4.0 calculation blocks. The method preserves prices but produces a large volume of conditions. Adoption would require separate measurements of script loading and in-game execution. The SSM 4K and REF releases remain unchanged.

## Building the conditions

The [generator](../../Instruments/RBG_SSM/platform_alloys.py) uses the [existing game data reader](../../Instruments/RBG_SSM/platform_parts.py). It read 162 component variants and 6 section types. Section requirements bring the total to 113 technologies. Technologies unlocking identical options by slot type, alloys, power and boost can share an `OR` group. Technologies involved in joint requirements or section access stay separate. This produced 86 groups including singletons.

- The first half of a loadout contains two armed sections, sensors and a computer. The second contains the reactor, two auxiliary slots and six utility slots. A booster uses a slot and scales with the chosen reactor. Both repeated and mixed components are allowed.
- Each half records cost, signed power draw and required groups. Pruning left 85,721 and 33,129 options respectively. The generator matched them by power headroom and cost modulo 50. The detailed comparison examined 4,315,719 candidate pairs.
- The 55 rates require 211,532 minimal sets of conditions. Each set uses `AND`, with `OR` between alternatives. Named conditions share repeated expressions. The trial script has 7,876 definitions including 55 price predicates.
- Within a row, the generator considers how often a prerequisite occurs and the possible cost of filling the applicable slots. It weights frequency by that contribution plus four rounding steps. This heuristic affects expression factoring only. It preserves rates and row order. The first build using frequency alone took 6,087,768 bytes.

## Preserving the maximum

1. A state of one half can be discarded if another loadout costs at least as much, uses no more power and requires a subset of its unlocks. Such a replacement works with any other half. Interchangeable slots need no permutations. Surplus power can be capped at the maximum demand of the other half.
2. For any feasible set of unlocks, choose an inclusion-minimal subset retaining the same rounded rate. Within that subset choose a loadout with the highest raw cost. For rate `P` the lowest eligible whole price is `P − 49`. The generator checks all input alloy costs for integrality. Power uses thousandths.
3. If fewer requirements on one half and the same opposite half still meet the lower limit, the set is not minimal. If a more expensive half fits under the same unlocks, the raw sum is not maximal. These two constraints bound the allowable cost loss and power interval when matching pairs. Remaining pairs also undergo a check for simultaneous changes to both halves. The generator verifies that the halves use disjoint groups in this model.
4. Every retained condition has a feasible loadout. Further unlocks preserve its availability. This rules out an overestimate and keeps the condition for the maximum available. The first matching row therefore returns the rounded maximum. Expanding all conditions back into clauses verified the factoring.

## Price verification

The [checker](../../Instruments/RBG_SSM/check_platform_alloys.py) parsed both trial files with the shared parser and recovered the original requirements for every row. The [independent slot model](../../Instruments/RBG_SSM/check_price.py#L20) priced one representative of each group in each of the 211,532 minimal sets. Every price matched. This covers every minimal set in the table. Supersets were sampled.

The scripts ran on 316 scenarios including 302 distinct sets of unlocks. The tests selected an example for every price and covered all 16 combinations of the four technologies in the specification. Other cases included direct grants, incomplete chains, three boosters, torpedo section requirements, uneven weapon and defense progress and 100 mixed sets with seed 462. Price and availability matched 0.4.0 in all 316 scenarios.

| Case | Raw alloys | Rate |
|---|---:|---:|
| No reactor, previous quote present | — | Quote cleared |
| Exact power limit, 200 power reactor and shields I | 453 | 500 |
| Rounding boundaries | 399 / 400 / 801 | 400 / 400 / 850 |
| Four technologies from the specification | 16 combinations | 9 × 600, 6 × 550, 1 × 500 |
| [4.6.2 snapshot](../../Instruments/RBG_SSM/tests/fixtures/platform_4_6_2.json) | 2,260 | 2,300 |
| Snapshot plus `tech_dark_matter_power_core` | 2,325 | 2,350 |
| All relevant technologies | 3,098 | 3,100 |

## Size and check counts

The static count for 0.4.0 includes the `rbg_ssm_4k_unit_calc_alloys` definition, four shared blocks `price_part_1`–`price_part_4` and rounding in `unit_round_alloys`. Initialization shared by all resources is outside the byte count of these definitions. The table count includes both complete files. Price selection takes 7,891 bytes and logical conditions take 4,943,807 bytes.

| Metric | 0.4.0 | Table |
|---|---:|---:|
| Distinct available rates in the scenarios | 55 | 55 |
| Bytes | 484,696 | 4,951,698 |
| Written occurrences of `has_technology` | 376 | 66,753 |
| Executed `has_technology` checks across 302 sets | 47,410 | 122,554 |
| Executed variable checks | 571,087 | 0 |
| Total individual checks | 618,497 | 122,554 |
| Median per set | 1,776.5 | 389.5 |
| Longest tested path | 25,733 | 1,470 |

The execution comparison isolates standard platform alloys including reactor setup. Counts include `has_technology`, `check_variable`, `check_variable_arithmetic` and `is_variable_set`. The model short-circuits logical expressions once their outcome is known. Separately, it visited 120,104 logical blocks in 0.4.0 and 113,937 in the table. The table also invoked named conditions 33,922 times. Engine runtime, memory and call overhead were not measured.

| Scenario | Rate | Checks in 0.4.0 | Table checks |
|---|---:|---:|---:|
| Starting set | 500 | 1,921 | 746 |
| 4.6.2 snapshot | 2,300 | 2,714 | 40 |
| Snapshot with new reactor | 2,350 | 1,452 | 39 |
| All technologies | 3,100 | 1,109 | 7 |
| Longest 0.4.0 path, `mixed_19_4` | 1,150 | 25,733 | 295 |
| Longest table path, `reactors` | 650 | 1,906 | 1,470 |

The table used fewer total individual checks in all 302 sets. It used fewer technology checks alone in 98 sets. The longest table path combined starting weapons with all reactors and boosters. This is the maximum observed in the sample. No bound was inferred for all possible unlocks.

## Reproduction

[Command and output files](../../Instruments/RBG_SSM/README_EN.md#ref-alloy-table) · [Table and comparison](../../Instruments/RBG_SSM/check_platform_alloys.py)

A clean build reproduced `table.json`, `generation.json` and both game scripts byte for byte. For each path, `cases.json` lists the technologies, first matching row and counters. This study excludes running Stellaris, editor integration, other resources, Soviet sections and ion cannons.
