# RBG_SSM_4K_REF — price updates after research

## Contents

- [Result](#result)
- [What to store](#what-to-store)
- [Bounding the search](#bounding-the-search)
- [Checks and script size](#checks-and-script-size)
- [Loading and batch grants](#loading-and-batch-grants)
- [Method](#method)

[Русский](RESEARCH_PRICE_CACHE_RU.md) · [Price table](RESEARCH_PLATFORM_ALLOYS_EN.md) · [Decision tree](RESEARCH_PRICE_TREE_EN.md) · Stellaris 4.6.2

## Result

The study covered 9,984 sequential unlocks for one standard mechanical platform before discounts with a **50-alloy step**. With 26 conditions the model skipped the price search 6,816 times (68.3%). The other 3,168 unlocks required searching only higher rates within a bounded range. The price increased 1,276 times. Every result matched a full calculation.

Including event dispatch and variable checks, the mean fell from 308.54 to 111.49 checks per unlock (63.9% fewer). The comparison uses the trial table. The 0.4.0 release uses a [different calculation](RESEARCH_DEFENSE_PRICES_EN.md). Stellaris runtime was not measured.

The recommended first trial uses 26 conditions. Using 135 reduces mean checks further at the cost of another 162,315 bytes. **Caching increases script size.** The initial price selection predicates still account for most of the text.

## What to store

1. Without a reliable price, check for a reactor and scan 55 rates from 3,100 down to 400 until the first match. Leave the price unavailable if there is no reactor.
2. Store the price, the ID of a condition ruling out every higher price, and the rule version on the country. ID 0 means no short condition is available. The 3,100 rate has a separate condition with an empty list. The price already identifies its table row, so there is no need to store which of 211,532 minimal sets established it.
3. Adding one technology leaves the old build feasible. When a watch list exists and the unlock falls outside it, the price must remain unchanged. Otherwise check for a possible increase and refresh the condition, even if the amount stays the same.

At 2,300 in [TEST.sav](RESEARCH_KEY_TECHS_EN.md), it suffices to watch `tech_dark_matter_power_core`, `tech_dragon_armor` and `tech_zro_launcher`. While all three remain absent, any of the other 29 unlocks can be skipped. Psionic shields alone leave the price at 2,300. The dark matter reactor gives 2,350 without those shields and 2,400 with them. When a watched technology appears, the calculation uses the full current technology set.

In one run at 1,800 both `tech_harbingers` and `tech_torpedoes_1` were absent. Unlocking torpedoes left the price at 1,800. The new upper bound depended on the absence of `tech_energy_torpedoes_1`, `tech_energy_torpedoes_2` and `tech_zro_launcher`. The old pair could no longer protect future updates.

## Bounding the search

All bounds are derived offline from the [minimal requirements for a complete platform](../../Instruments/RBG_SSM/platform_alloys.py). Technologies with identical effects form 86 groups.

- **Watch list.** Disable the groups on the list and enable everything else. If the maximum still equals the cached price, it cannot increase until one of those groups becomes available. To find lists, pick one set attaining the maximum and exclude each of its groups in turn. Any reduction must exclude at least one of them. Recurse to the desired depth, removing duplicates and lists with redundant exclusions. Up to three groups yielded 26 conditions for 13 distinct prices. A group can contain several technologies.
- **Equivalent or stronger technology.** Skip an unlock if an existing technology can replace it in every minimal set without lowering the rate. Of 81 groups capable of raising an available price, 59 have at least one such substitute. For example, once Reactor Booster III is available, Reactor Booster II cannot raise the price.
- **Upper bound.** For each minimal set at price `P`, remove the group under consideration and compute the maximum `B` on the remainder. When replacing a reactor, substitute the weakest one because the platform was already available before the event. The previous price was at least `B`, so the increase cannot exceed `P − B`. Record the largest increase and the highest reachable rate for each group across possible increases. Starting at the smaller of the two limits (old price plus maximum increase and the absolute rate limit), search down to the first matching rate strictly above the previous price. Keep the old rate if none match.

Any higher maximum must have a minimal set including the new group. Otherwise that maximum would already have been available. This justifies the bounds for single unlocks. Of 113 technologies, 34 can add at most 50 and 13 at most 100. Six cannot raise an already available price. The first reactor is always handled separately.

## Checks and script size

| Sequence | Unlocks | Increases | Searches skipped | Full checks per unlock | Cached checks per unlock |
|---|---:|---:|---:|---:|---:|
| Start to all, by tier | 3,328 | 460 | 2,174 | 391.56 | 134.70 |
| Start to all, arbitrary order | 3,328 | 347 | 2,466 | 191.71 | 74.47 |
| Start to TEST.sav set | 2,304 | 374 | 1,247 | 459.99 | 175.03 |
| TEST.sav to all | 1,024 | 95 | 929 | 77.65 | 13.45 |
| **Total** | **9,984** | **1,276** | **6,816** | **308.54** | **111.49** |

Counting only technology queries inside the price predicates and initial reactor check, the full search costs 252.06 per event. Simply dropping rows at or below the cached price yields 226.54. With bounds, substitutes and 26 conditions the mean falls to 58.86. In the first series, including all checks, tier I averaged 379.77 versus 850.21 and tier V averaged 14.88 versus 109.78. The longest observed path took 1,428 checks with caching and 1,461 for a full lookup. Both are sample maxima.

| Maximum groups per list | Conditions | Searches skipped | Checks per unlock | Estimated bytes |
|---|---:|---:|---:|---:|
| Bounds and substitutes only | 0 | 6,512 | 128.15 | 5,032,270 |
| 3 | 26 | 6,816 | 111.49 | 5,060,642 |
| 4 | 62 | 6,877 | 110.39 | 5,109,862 |
| 5 | 135 | 7,331 | 101.97 | 5,222,957 |
| 6 | 235 | 7,376 | 102.17 | 5,396,775 |

Size includes 4,951,698 bytes for the existing trial table and a compact in-memory rendering of additional effects. The 26 conditions add 108,944 bytes (2.2%). All paths share the same price predicates. The estimate excludes common mod events, UI and game integration.

## Loading and batch grants

On load, verify the version, presence of a price, agreement between the condition ID and rate, feasibility of that price row and absence of all groups on the list. If any check fails or there is no short condition, recalculate in full. The saved price could be confirmed directly in 45 of 316 control cases. Technology loss was also tested without changing the version.

For 192 simultaneous grants, using only `last_increased_tech` gave 74 incorrect results. Across 48 trials per batch size, there were 5 errors for two technologies, 9 for four, 22 for ten and 38 for 25. Checking the saved condition against the actual unlocks and falling back to a full calculation matched all 192 results. In 87 cases the price was confirmed immediately. Applying the same 1,968 unlocks individually with a separate update after each also produced correct final prices.

Before integration, verify [research and load event ordering](../../RBG_SSM_4K/mod/events/rbg_ssm_4k_platform.txt) in game for regular research, batch grants and loading. Use load-style validation whenever a single change cannot be established. If the engine can omit the event, revalidate before consuming the price. Changing the rule version or section mode requires a reset.

## Method

- Inputs were the [nine starting technologies](../../Instruments/RBG_SSM/check_platform_alloys.py), [81 technologies in the snapshot](../../Instruments/RBG_SSM/tests/fixtures/platform_4_6_2.json) and 113 in the table. Each series had 32 permutations. For each run the set difference was sorted by key and shuffled with `random.Random(seed).shuffle` in Python 3.14, using seeds 462–493. Series one and three then used a stable sort by `tier`, special tiers last. These are synthetic grants without assumed prerequisites. Initial cache population is excluded from unlock counts.
- The full variant scans 113 alphabetical `last_increased_tech` keys until a match. With no active list, the cached variant scans 107 keys capable of raising an existing rate. Active lists are selected by bisecting the ID range. For multiple lists at a price, test the shortest by technology count first, breaking ties by numeric group mask. The price search bisects the ordered range and skips unreachable intervals, expensive half first. Counts include `last_increased_tech`, `has_technology`, `check_variable` and `is_variable_set`. Assignments, calls and logical blocks carry no separate cost in this model.
- All 8,978 distinct sequence states matched the [independent slot calculation](../../Instruments/RBG_SSM/check_price.py). Additional checks covered upper bounds for 235 lists, 24 orders of the four key snapshot unlocks, 113 repeated grants, 104 grants without a starting reactor and 631 single technology removals. The 316 cases covered initialization, reload, a version change, loss of all reactors and missing saved prices.
- The shared parser read five in-memory effect layouts. For the 26-condition variant the [script model](../../Instruments/RBG_SSM/check.py), supplied with the price row results and query counts, reproduced the check count, price and condition ID at every step. The sequences are samples. Their frequencies do not predict actual campaign unlocks.
- Run data are under `TMP/RBG_SSM_4K_REF/alloys/study/cache50/`. Release files, generator and game settings are unchanged. Other resources, ion cannons, special sections and discounts were outside this experiment.
