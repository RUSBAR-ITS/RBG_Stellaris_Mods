# CZRM — planetary features on the Infrastructure tab

## Contents

- [Panel layout](#panel-layout)
- [Prototype data](#prototype-data)
- [Verification](#verification)

Trial closed. Version 1.1.9 removes the trial list and leaves the 180-unit strip empty. The original specification and the 1.1.8 trial result follow.

## Panel layout

Approved specification for a trial layout based on CZRM 1.1.7. For the selected colony, show features that affect district limits or resource output from jobs in those districts. Use the 180-unit GUI strip between the planet portrait and the colony summary. Align the top with the colony summary and the bottom with the lower edge of the indicators beneath the portrait. Use the shared horizontal and vertical margins of 5 and 10 units.

Show the native icon and a short effect for each feature. Group multiple relevant effects under the same icon. On hover, show the feature name and details. Counters, blockers and clearing actions are outside the scope of this panel. Leave the strip empty when no features qualify. Scroll the panel vertically only when its entries overflow.

## Prototype data

Use the active `S05_G024_MS012_R024_default` profile for the first trial. Read the selected planet's features and their actual in-game effects. The values below are acceptance examples.

| Feature | Expected meaning of the short entry | Vanilla definition |
|---|---|---|
| Mineral Fields | +1 maximum mining district | `common/deposits/01_planetary_deposits.txt`, `d_mineral_fields` |
| Rockworm Hive | +20% minerals from jobs and +5 maximum mining districts | `common/deposits/11_astral_planes_deposits.txt`, `d_rockworm_hive` |

The native `planet_deposit_entry` exposes `deposit_icon`, `deposit_name` and `deposit_effects`. In CZRM, the Management tab owns `deposits_list`. First test whether the engine populates a separate list on Infrastructure while the native Management list remains accessible, and whether the relevant entries can be filtered. Use game localization and data for names and effects. If GUI binding or filtering is unavailable, record the result before choosing another implementation.

Build 1.1.8 places a second `deposits_window/deposits_list` under `summary_window/colonized_planet_window`. Use the native Management list for the same colony as a control. The game definitions examined expose no data-source binding or effect filter on `smoothListboxType`. This build tests population: an empty strip with a populated control suggests a binding issue, and blocker entries indicate an unfiltered list. The native UI Overhaul Dynamic row is 428 units wide and the panel is 170 units wide, so some text may be clipped in this trial.

## Verification

In-game trial on Unity, 9 December 2026, version 1.1.8. The Infrastructure screenshot shows only the background between the portrait and the colony summary. The launcher enabled 1.1.8, the active GUI matched the default preset, and the game started after the GUI file was written. The error log for this launch contains no references to the mod's GUI file or the feature-list widgets. The second list showed no entries. The screenshot did not cover Management on the same run, so this observation does not pinpoint where data binding failed.

- Check the panel bounds at all three portrait heights, the position of adjacent widgets and independent district scrolling.
- In game, compare the icon, tooltip name and effect value with the same feature on Management. For a feature with two effects, check both.
- Switch between colonies with different features, including a colony with no qualifying features. Check that the previous planet's entries disappear and blockers are excluded.
- With a long list, check that the final entry is reachable and the mouse wheel still works over the adjacent district grid. Consider applying the layout to the remaining presets after the in-game trial.
