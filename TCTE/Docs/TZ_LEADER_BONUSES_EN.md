# TCTE — independent leader pool and capacity controls

## Contents

- [Scope](#scope)
- [Menus](#menus)
- [Bonus calculation](#bonus-calculation)
- [Saved games](#saved-games)
- [Verification and release](#verification-and-release)

## Scope

Approved 2026-12-18. Implemented in TCTE 0.0.17. Baseline — TCTE 0.0.16, Tass Cheat Tool `20261124` from Workshop `682851228` and Stellaris `v4.6.*`. [Русский](TZ_LEADER_BONUSES_RU.md)

Keep the route from the capital planet decision through the main cheat menu (`tass_cheat.1`) to leader cheats (`tass_cheat.2`). Override the Tass file `events/tass_cheat_events_2_leader.txt` in TCTE. Replace the single-use `tass_cheat.2.leader_cap` action with two adjacent options. Preserve the other 12 actions in their current order, including manual pool refresh and exit. Leave [Extra Envoys](TZ_ENVOYS_EN.md) and its technology unchanged.

## Menus

| Option | Effect per class | Steps in either direction |
| --- | --- | --- |
| Leader pool | Number of recruitment candidates | 5, 10, 25, 50, 100, 500 |
| Leader capacity | Number of supported leaders | 5, 10, 25, 50, 100, 500 |

Each option opens a separate menu for the player's empire. Plus buttons add the selected amount to the current bonus and minus buttons subtract it. For example, +25, +10 and −5 yield a total of +30. Show the actual bonus for the selected menu in its description using the country variable. Exclude bonuses from other sources from that figure.

The minimum is 0. Disable subtraction when the selected step exceeds the current bonus. Reset clears only the selected bonus. Disable Reset at zero. Set no upper limit in the mod. After a change, reopen the same menu with the updated value. Back returns to `tass_cheat.2`. Entering, returning and reopening leave bonuses and candidates unchanged. The main menu continues to manage `tass_cheat_menu_on`.

When the pool size changes, call `refresh_leader_pool = yes` once after recalculation. Warn players in the description that candidates may change. Capacity adjustments leave the pool intact. Keep all employed leaders when capacity drops and retain the game's standard over-cap effects.

## Bonus calculation

Store two independent integer variables and two permanent modifiers with a base value of +1 per empire. The pool modifier contains only `country_leader_pool_size` and the capacity modifier only `country_leader_cap_add`. Prefix new objects and keys with `tcte_`. Display zeros correctly on first entry.

After each change, remove the previous modifier for the selected parameter if present. For a positive value, reapply it once via `add_modifier` with `multiplier` set to the country variable. Leave it removed at zero. Follow `update_meditation_unity_bonus` in the game's `common/scripted_effects/forceofwill_scripted_effects.txt`. The syntax is documented in `logs/script_documentation/effects.log`. No technologies, periodic events or changes to base class values are required.

## Saved games

An existing `modifier_tass_leader_cap` remains a separate source of +20 pool size and +50 capacity. It does not block the new settings. Show it on a separate line if active. The new commands never grant, change or remove it. Both new bonuses start at 0. Preserve bonuses from other sources. Both values must match their active modifiers after saving and loading.

## Verification and release

[Validation for 0.0.17](../../TMP/TCTE/leader_bonuses_validation_0.0.17.json) covered 122 scripts and 3024 modeled button scenarios. Both languages and all 146 archive files were checked. The user performs in-game testing.
1. Compare the event against the installed Tass version. Verify bindings, player-only access, navigation, every step in both directions, zero, reopening, independence and the count of pool refresh calls. Cover both a fresh start and a previously enabled Tass bonus.
2. Provide English and Russian strings. Check `MOD_COUNTRY_LEADER_POOL_SIZE`, `RECRUITABLE_LEADERS`, `MOD_COUNTRY_LEADER_CAP_ADD`, `BACK` against game files and project references. Check substitutions and the glossary.
3. During implementation update both descriptors, guides, changelogs and lists of changes to Tass and Stellaris. Verify archive contents. Preserve the Tass dependency and load order. Leave the game, Workshop files and playset untouched.
4. In game, the user checks the values before and after changes, the candidate list, capacity below the number of hired leaders, save and reload, menu navigation and a fresh `error.log`. Check pool refresh time separately for large steps.
