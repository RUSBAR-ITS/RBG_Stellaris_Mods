# RB_ST — Soviet hulls in Conquest focus tasks

## Contents

- [Scope](#scope)
- [Counters](#counters)
- [Checks](#checks)

## Scope

Addendum to the [Soviet hull specification](TZ_SOVIET_HULLS_EN.md) for Stellaris 4.6.2 and RB_ST 1.0.3. [Русская версия](TZ_FOCUS_COUNTERS_RU.md)

Register an RB_ST handler for `on_ship_built`. When a Soviet ship or platform completes construction, increment its owner's matching vanilla counter by one while below the goal. Use the hull identifier at completion. Toggling the edict preserves progress. Count completions even before the task card appears.

In existing campaigns, count only new completions. Leave previously built ships and platforms uncounted. Do not add a save-load handler, periodic checks or counter resets. Leave vanilla events, cards, rewards and localization unchanged.

## Counters

| Soviet hull | Owner variable | Vanilla threshold | Value in 4.6.2 |
|---|---|---|---:|
| `rb_st_corvette` | `focus_built_corvettes` | `@focus_goal_built_corvettes` | 5 |
| `rb_st_military_station_small` | `focus_built_platforms` | `@focus_goal_built_platforms` | 3 |
| `rb_st_destroyer` | `focus_built_destroyers` | `@focus_goal_built_destroyers` | 20 |
| `rb_st_battleship` | `focus_built_battleship` | `@focus_goal_built_battleships` | 10 |
| `rb_st_titan` | `focus_built_titans` | `@focus_goal_built_titans` | 2 |
| `rb_st_juggernaut` | `focus_built_juggernaut` | `@focus_goal_built_juggernaut` | 1 |

Preserve the owner conditions in `events/focus_events_1.txt`. Corvettes require a country of type `default` without `civic_beastmasters`. For titans and juggernauts, check and increment the same variable the task card reads. Use thresholds from `common/scripted_variables/09_scripted_variables_focus.txt`.

## Checks

- Compare the six identifiers with RB_ST hulls and the variables and thresholds with the game tasks. Check event registration, block syntax, counter boundaries and exclusion of other hulls.
- In game, load an existing campaign. Progress should remain unchanged until the next completion. Starting from zero, build five Soviet corvettes and three Soviet platforms. Verify both objectives and that reloading grants no additional credit.
- Check shared progress across vanilla and Soviet builds, toggling the edict with an order in progress, the other four tasks and single credit for vanilla ships.
