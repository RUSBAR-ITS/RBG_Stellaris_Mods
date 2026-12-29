# RBG_SSM_4K_REF — eliminating technology checks along a decision path

## Contents

- [Rounding recommendation](#rounding-recommendation)
- [Necessary checks](#necessary-checks)
- [Order and tree size](#order-and-tree-size)
- [Other resources](#other-resources)
- [Method and verification](#method-and-verification)

[Русский](RESEARCH_PRICE_TREE_RU.md) · [Source table](RESEARCH_PLATFORM_ALLOYS_EN.md) · [Key technologies](RESEARCH_KEY_TECHS_EN.md) · Stellaris 4.6.2

[Price updates after research](RESEARCH_PRICE_CACHE_EN.md) covers when to keep the previous rate and how to bound the search after an unlock.

## Rounding recommendation

Keep the **50-alloy step** for standard mechanical platforms. Across 302 distinct sets, moving to 100 reduced queries along the tree by 8.9%. The starting set took the same number of queries. In 142 of 301 sets with a reactor the unit price rose by 50 before discounts. That adds 1,000 alloys for 20 platforms. Frequencies describe the test cases only.

| Metric | Step 50 | Step 100 |
|---|---:|---:|
| Rates | 55 | 28 |
| Minimal requirement sets | 211,532 | 109,798 |
| Bytes in the previous descending price format | 4,951,698 | 2,946,490 |
| Descending price queries, total | 122,554 | 66,250 |
| Tree queries, total | 14,066 | 12,816 |
| Mean tree queries | 46.58 | 42.44 |
| Median | 43 | 38 |
| Maximum in the test cases | 90 | 89 |
| Maximum across all tree paths | 105 | 105 |
| Distinct decision nodes after sharing repeated branches | 209,809 | 117,738 |

Count every `has_technology` query, including each alternative actually tested. A tree path reads each technology at most once. At step 50 queries fell by 88.5% relative to the [trial table](RESEARCH_PLATFORM_ALLOYS_EN.md). Short paths still require many branches. Byte counts apply only to the previous format. The results do not justify exporting the full tree into game scripts.

## Necessary checks

When only technology answers are known at the first calculation, the result must hold for any completion of unchecked inputs. Direct grants are allowed. Each test case was evaluated for the smallest number of answers sufficient to establish its price. Their mean gives a lower bound for any exact tree on this sample. A common order may miss individual minima.

| State | Minimum at 50 | Tree at 50 | Minimum at 100 | Tree at 100 |
|---|---:|---:|---:|---:|
| Start | 76 | 85 | 76 | 85 |
| Start with all reactors and boosters | 65 | 71 | 56 | 60 |
| TEST.sav snapshot | 9 | 10 | 8 | 9 |
| Snapshot with dark matter reactor | 9 | 10 | 8 | 10 |
| All unlocks | 5 | 6 | 4 | 5 |
| No reactor | 6 | 6 | 6 | 6 |
| Sample mean | 40.29 | 46.58 | 36.22 | 42.44 |

At the start two positive and 74 negative answers suffice under both rules. The price of 500 is already a multiple of 100. Every increase above 500 still has to be ruled out.

For [TEST.sav](../../Instruments/RBG_SSM/tests/fixtures/platform_4_6_2.json) at step 50, the following condition establishes exactly 2,300.

- Unlocked — `tech_zero_point_power`, `tech_reactor_boosters_3`, `tech_torpedoes_1`, `tech_energy_torpedoes_2`, `tech_archaeoarmor` and `tech_combat_computers_3`.
- Locked — `tech_dark_matter_power_core`, `tech_zro_launcher` and `tech_dragon_armor`.

The remaining 104 technologies can be in any state. The chosen tree also asks about Psionic Shields. The [four future unlocks study](RESEARCH_KEY_TECHS_EN.md) already knew 81 technologies. This test establishes the price from scratch. As long as all nine answers hold, the price remains unchanged. Changing one answer invalidates this condition even if the price stays the same.

## Order and tree size

Reactors are checked first in descending order. With no reactor the price is unavailable. Identical continuations are shared. A check disappears if both branches always give the same answer. Seven orders were compared for alloys at step 50.

| Order after the reactor | Nodes | Mean |
|---|---:|---:|
| Weapons, defenses, auxiliary systems including boosters, computer, sensors | 547,209 | 49.98 |
| Defenses, weapons, auxiliary systems including boosters, computer, sensors | 606,542 | 48.87 |
| Boosters, defenses, weapons, other systems, computer, sensors | 411,942 | 47.95 |
| Boosters, weapons, defenses, other systems, computer, sensors | 203,731 | 48.16 |
| Boosters, weapons, other systems, defenses, computer, sensors | 315,772 | 49.99 |
| Boosters, weapons, defenses, other systems, sensors, computer | 202,372 | 48.11 |
| Boosters, weapons by contribution, defenses, other systems, computer, sensors | 209,809 | 46.58 |

For the first six variants weapons start with Zro, Neutron and Proton Launchers, Space Torpedoes, Harbingers, Swarmer Missiles, torpedoes III and II and `tech_scourge_missile_1`. The last variant checks Zro Launchers followed by section access via Space Torpedoes and Harbingers. The remaining order follows maximum alloy contribution when repeating an item across its slot type. Ties favor lower power draw, then identifier order. An eighth variant checking all equipment before defenses and weapons stopped at the limit of 2,200,000 intermediate nodes. Global optimality was not established.

## Other resources

The model uses [current rules](../RBG_SSM_4K/TZ_PLATFORM_TECH_PRICE_EN.md) and a standard mechanical platform. Each resource has its own maximum. Price counts include zero. Queries after shared reactor selection were counted on 301 distinct sets with available prices. Other resources use the fourth order from the table above.

| Resource | Prices | Maximum | Requirement sets | Nodes after reactor | Mean queries |
|---|---:|---:|---:|---:|---:|
| Exotic gases | 5 | 20 | 410 | 233 | 10.66 |
| Volatile motes | 3 | 10 | 108 | 19 | 10.56 |
| Rare crystals | 4 | 15 | 143 | 22 | 6.61 |
| Minor artifacts | 23 | 520 | 234 | 245 | 8.60 |
| Dark matter | 4 | 7 | 4 | 2 | 1.00 |
| Zro | 11 | 11 | 223 | 170 | 10.61 |
| Nanites | 11 | 14 | 44 | 33 | 4.47 |
| Living metal | 2 | 2 | 12 | 1 | 1.00 |
| Minerals | 2 | 100 | 12 | 1 | 1.00 |

The nine resources together have 1,190 requirement sets and 726 nodes after the reactor. Individually they are much simpler than alloys. Together they need another 54.51 queries on average with separate traversals. Counting the same query only once across these resources brings that to 44.92. The in-game cost of reusing answers was not assessed.

## Method and verification

- Starting from the [source data](../../Instruments/RBG_SSM/platform_alloys.py), remove conditions that require a locked technology and drop satisfied requirements for unlocked ones. If a subset already secures the same or a higher price, the larger set is redundant for that price. Equal residual problems share a continuation. The highest available price is preserved for every input.
- Rounding the step 50 result up to step 100 is exact because 100 is a multiple of 50. Merging terminal prices and independently rebuilding the graph from the reduced table produced identical graphs. Both steps were checked on 211,532 original minima and 316 scenarios. The [previous formatter](../../Instruments/RBG_SSM/platform_alloys.py) ran in memory. Step 50 matched the previous trial in bytes and query counts.
- For the lower bound, find a shortest path allowing known unlocks to be removed while preserving the price and separately a path allowing missing unlocks to be added. The first counts one positive answer per retained group. The second counts all negative answers in each group that must stay excluded. Monotonicity guarantees the same result between the bounds. The [independent slot calculation](../../Instruments/RBG_SSM/check_price.py#L20) confirmed both bounds for all 302 cases under both steps.
- Other resources used thousandths precision, standard rounding and the separate dark matter rule. All 1,190 minimal sets with group representatives and the test cases with reactors were checked. All comparisons matched.
- Analysis ran in memory. Release files, generator, rounding and launcher configuration are unchanged. Stellaris speed and memory were not measured. The conclusions were not tested separately for ion cannons or special sections.
