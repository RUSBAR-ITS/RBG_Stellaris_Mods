# TCTE — Construction Ship Speed policy specification

## Contents

- [Menu placement](#menu-placement)
- [Levels](#levels)
- [Applying the effects](#applying-the-effects)
- [Verification](#verification)

## Menu placement

Approved by the user on 2026-12-15. Implemented in TCTE 0.0.11 based on TCTE 0.0.10, Tass Cheat Tool `20261124` and Stellaris `v4.6.*`. [Русский](TZ_CONSTRUCTOR_SPEED_RU.md)

Add one policy named **10. Construction Ship Speed** to **Construction** (`tass_cheat_construction`) after item 09 for terraforming. Only human players can use the policy. The default option is Unmodified (`$tass_no_buff$`). Each of the five levels sets all three effects together.

Preserve the 94 existing Tass policies, including Fleet settings 12 and 13. Leave construction speed, travel speed inside a hyperlane, jump drive range and jump drive cooldown unchanged. The policy grants no new travel capabilities.

## Levels

Reductions apply to the base preparation time per crossing. Values in parentheses estimate the remaining preparation time without other bonuses.

| Level | Sublight speed | Hyperlane entry | Hyper Relay transit |
| --- | ---: | ---: | ---: |
| Unmodified | 0% | 0% (15 days) | 0% (10 days) |
| I | +100% | −6.67% (14 days) | −10% (9 days) |
| II | +200% | −13.33% (13 days) | −20% (8 days) |
| III | +500% | −20% (12 days) | −50% (5 days) |
| IV | +1,000% | −33.33% (10 days) | −70% (3 days) |
| V | +5,000% | −66.67% (5 days) | −90% (1 day) |

Stellaris 4.6.2 sets `HYPERLANE_WINDUP = 150` at 10 ticks per day in `common/defines/00_defines.txt` and `relay_bypass.windup_time = 10` in `common/bypass/00_bypasses.txt`. Use negative fractions of 1/15, 2/15, 3/15, 5/15 and 10/15 for hyperlane entry. Use −0.1, −0.2, −0.5, −0.7 and −0.9 for relays. Show percentages in the tooltip. Day estimates use the base values. Drive upgrades, other bonuses and rounding can affect the result.

## Applying the effects

- Limit the effects to the player's four construction ship types, `constructor`, `engineer_vessel`, `nomads_constructor` and `nomads_engineer_vessel`. Each ship benefits only from travel methods it can use.
- Apply one modifier for the selected level directly to each eligible ship. Include `ship_speed_mult`, `ship_windup_mult` and `relay_bypass_ship_windup_mult`. Exclude the empire-wide `relay_bypass_empire_windup_mult`. The game registry lists the ship modifier for relays. Its actual effect needs in-game verification.
- Update existing ships when the player changes the setting. Apply the current level to newly built construction ships through `on_ship_built`. Prevent stacking. Unmodified removes only the effects of this policy. Avoid periodic fleet scans.
- Use the `tcte_` prefix for new identifiers and separate mod files. Supply English and Russian localization. Preserve Stellaris and Tass definitions. At release, update the version, both README files, changelogs and lists of affected functions.

## Verification

After testing 0.0.12 the user requested a fix for six missing localization keys. In 0.0.13 add `tcte_constructor_speed_1_name` through `tcte_constructor_speed_5_name` in both languages, referencing the corresponding options, and point `mod_relay_bypass_ship_windup_mult` to the vanilla label `mod_relay_bypass_windup_ship_mult`. Check reference expansion and verify that all gameplay scripts remain unchanged. After restarting, check the new `error.log` and verify the visibility of item 10 separately.

Step 1 is complete. The model covered 144 combinations of starting and selected levels across four ship types, including repeated application. Steps 2–4 require in-game testing by the user. [Validation results](../../TMP/TCTE/constructor_speed_validation.json)

1. Check the category, six options, three values per active level, four ship types, modifier scopes and references in both languages. Validate file structure and verify that existing policies remain unchanged.
2. In an existing save, open Construction. Compare baseline and levels I–V on an existing construction ship without other boosts. Measure sublight travel, hyperlane entry preparation and preparation between two linked Hyper Relays separately. At level V the expected preparation times are about 5 days and 1 day respectively.
3. Compare a science ship and a military ship on the same route. Test a newly built construction ship, the sequence V → II → Unmodified, saving and reloading. Check interactions with an upgraded hyperdrive and Fleet policies 12 and 13. Review the latest `error.log`.
4. If the ship modifier fails to shorten Hyper Relay preparation, record the result and agree on a follow-up with the user. Keep the bonus restricted to construction ships.
