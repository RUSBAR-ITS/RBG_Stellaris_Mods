# TCTE — Dyson Swarm and Arc Furnace capacity specification

## Contents

- [Policy change](#policy-change)
- [Bonuses by level](#bonuses-by-level)
- [Verification and release](#verification-and-release)

## Policy change

Approved by the user on 2026-12-15. Implemented in TCTE 0.0.15 based on TCTE 0.0.14, Tass Cheat Tool `20261124` and Stellaris `v4.6.*`. [Русский](TZ_MEGASTRUCTURE_LIMITS_RU.md)

Extend the existing **07. Megastructure** policy (`tass_policy_cheat_mega_construction`) under Construction. Add two country modifiers to every active option in the [policy file](../common/policies/tass_cheat_policy_02_07_mega_construction.txt). `dyson_swarm_limit_add` increases the number of Dyson Swarms an empire can sustain. `arc_furnace_limit_add` does the same for Arc Furnaces.

Preserve option identifiers, order, availability, construction speed and simultaneous construction capacity. One level controls all four effects. Do not introduce another policy, events or load handlers. Preserve technology requirements, placement rules and the limits for citadels and all other megastructures.

## Bonuses by level

| Level | Dyson Swarms | Arc Furnaces |
| --- | ---: | ---: |
| Unmodified | 0 | 0 |
| I | +5 | +5 |
| II | +10 | +10 |
| III | +25 | +25 |
| IV | +50 | +50 |
| V | +100 | +100 |
| VI | +200 | +200 |
| VII | +400 | +400 |
| VIII | +600 | +600 |
| IX | +800 | +800 |
| X | +1000 | +1000 |

The maximum **policy bonus** is 1,000 for each type. Each capacity is calculated independently. Selecting a new level replaces the previous bonus. Unmodified removes both policy bonuses.

The game adds bonuses in `common/script_values/04_script_values_machine_age.txt`. The technology for each structure grants +3 and Mega-Engineering grants another +2 to each capacity. With these technologies, level X brings both limits to 1,005. The Arc Welders origin adds another +1 for Arc Furnaces, bringing their limit to 1,006. Keep the game formulas intact.

## Verification and release

Items 1–3 are complete. The [report](../../TMP/TCTE/megastructure_limits_validation_0.0.15.json) covers the 11 options and comparison with 0.0.14. Item 4 requires in-game verification by the user.

1. Update Russian and English descriptions for the policy and all active levels. Distinguish the two capacity bonuses from simultaneous construction capacity. Reference existing modifier labels.
2. Compare all 11 options with 0.0.14 in static tests. Check the table values, absence of new effects on Unmodified, preservation of existing effects and other policies, localization, versions and archive contents.
3. Update the descriptors and both languages of the README, changelog and lists of affected Tass and Stellaris features. Include only runtime TCTE files and the descriptor in the archive.
4. In game, restart and check item 07 in the current save. Compare limits in eligible systems while switching from Unmodified to I, X, II and back to Unmodified. Verify that both bonuses change without stacking. Check the previous construction effects and the fresh `error.log`.
