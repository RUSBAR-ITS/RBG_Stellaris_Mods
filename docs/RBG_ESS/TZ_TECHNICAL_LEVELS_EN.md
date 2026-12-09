# Expanded Starbase Slots — an unavailable technical tier

## Contents

- [First experiment](#first-experiment)
- [Verification](#verification)
- [In-game result](#in-game-result)
- [Second experiment](#second-experiment)
- [Second experiment result](#second-experiment-result)

## First experiment

The first experiment is approved for RBG_ESS 0.0.8 and Stellaris 4.6.1. It tests whether the game takes the next tier's capacity into account and rejects an order to upgrade to it. The rule applies to every station of each supported type.

| Object | Vanilla tier receiving the `next_level` link | Target technical tier |
| --- | --- | --- |
| Starbase | `starbase_level_citadel` | `rbg_ess_level_citadel` |
| Orbital Ring | `starbase_level_orbital_ring_tier_3` | `rbg_ess_level_orbital_ring` |
| Deep Space Citadel | `starbase_level_deep_space_citadel_3` | `rbg_ess_level_deep_space_citadel` |
| Waystation | `starbase_level_waystation_3` | `rbg_ess_level_waystation` |

Give each target a distinct hull with the `rbg_ess_` prefix and the technology requirements of its final vanilla hull. Each technical hull has capacity for 300 modules and 300 buildings. Both slot key lists on the corresponding technical tier cover positions 1 through 300. Keep `is_waystation = yes` on the Waystation tier. Set `upgrade_possible = { always = no }` on the **target** tier. Vanilla tier II and III Orbital Rings use this field to check upgrade requirements. Give each technical target an identifiable name in English and Russian.

The active hull supplies the starting capacity. The existing menu adjusts the selected station's bonus one slot at a time. The value of 300 applies only to the technical target. Use the native upgrade arrow for the experiment.

## Verification

- Check the four links, the definitions of all four target tiers and hulls, and the blocking condition on each target. Compare the existing upgrade paths and their requirements with the original definitions.
- For each target check both hull modifiers and both ordered lists of 300 unique keys. In game, compare locked and unlocked positions at zero bonus. Add one slot on the selected station and try to queue an eligible building there, or a module on a Waystation. Record the state of another station of the same type and any slot-key errors in `error.log`.
- In game, order the upgrade from the penultimate tier to the final vanilla tier for each type with its requirements met. For Orbital Rings, also check the colony requirements.
- At the final vanilla tier, test with an empty queue, sufficient resources and all required technologies, including a run with `research_all_technologies`. Record whether the UI recognizes the correct technical target and explains why the upgrade is unavailable. Try both a click and the `U` shortcut in the command view. The queue must stay empty and the station must retain its tier after unpausing. Record an inconclusive result if the reason cannot be established.

## In-game result

On 9 December 2026 the player verified adding and removing building slots on a regular Citadel. The log for Deneb Station on 2200.07.12 records a base of 4 and a bonus rising from 0 to 6 with one slot occupied. The screenshots show four and ten unlocked slots respectively. The technical tier's upgrade arrow is visible and disabled. Its tooltip lists 300 module slots and 300 building slots and shows the unmet “Never” condition.

Ordering a building in an added slot, using the `U` shortcut, and testing the other three station types still require separate in-game checks.

## Second experiment

Version 0.0.9 tests hiding the unavailable upgrade for the four station types listed above. In both windows a scripted button matching the panel color covers the native arrow. In the starbase window it also covers the next tier name. The waystation window has no separate next tier label. The button's `potential` checks the selected station hull. Clicking the cover has no game effect. The technical tier enforces the upgrade restriction.

After restarting Stellaris, check the following in game.

1. Open the Command tab at the final playable tier of each station type. The arrow and technical tier name should disappear. Hover over the former arrow long enough for a tooltip to appear. There should be no upgrade tooltip or highlight. Click there and press `U`. The queue should stay unchanged. Check that the adjacent downgrade control is accessible.
2. At the penultimate tier, check the normal arrow and tooltip. With the requirements met, order an upgrade by mouse, cancel it and repeat with `U`. After the upgrade completes, the cover should hide the arrow. A lower tier with unmet requirements should still display the native arrow.
3. Switch between stations at different levels, including two objects in the same system. At the final playable tier, add and remove a spare slot. Check a building slot on a starbase, orbital ring and deep space citadel, and a module slot on a waystation.

## Second experiment result

In version 0.0.9 the technical upgrade arrow and name were hidden on Deneb Citadel, the tier III Unity orbital ring and the tier III Gagarin deep space citadel. The player confirmed the tooltip disappeared. The solid cover remained visible against the translucent panel and played a sound when clicked.

The player accepted the workaround after testing version 0.0.10 on Deneb Citadel. The tier row appeared seamless, the technical upgrade arrow and name were hidden, and clicking the former arrow position was silent.

For version 0.0.10, open a final-tier station against both bright and dark map regions. Check that the tier row has a continuous background with no visible cover edge. Hover and click where the next-tier label and arrow used to be. Both areas should remain silent, with no tooltip or change to the queue. Repeat in the separate waystation window. At a lower tier, check the native sound, tooltip and upgrade order by mouse and with `U`.
