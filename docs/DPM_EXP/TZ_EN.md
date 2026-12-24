# DPM_EXP 0.0.1 — Defense platform design labels

## Contents

- [Goal](#goal)
- [Button on the Defenses tab](#button-on-the-defenses-tab)
- [Label controls](#label-controls)
- [Interface checks](#interface-checks)
- [Test procedure](#test-procedure)
- [Evaluation](#evaluation)

## Goal

Test whether Stellaris 4.6.2 (`v4.6.*`) can display different numbers beside two design names in the platform construction list and defense queue of one starbase. The ship designer must retain the original names. [Русская версия](TZ_RU.md)

The standalone local mod `DPM_EXP` belongs in `DPM_EXP/mod/`. Use the `dpm_exp_` prefix, RU and EN localization, the external `DPM_EXP.mod` launcher descriptor, a bilingual changelog and a bilingual list of affected vanilla objects. The user manages the playset. Leave game, Workshop, ESS, RB_ST and existing save files untouched.

## Button on the Defenses tab

Open an owned starbase, select **Defenses** and click **Labels** to the right of the tab heading, above the build queue. The tooltip reads “Defense platform design labels”. The button remains available when the queue is empty. The full experiment runs through the game interface without the console, typed IDs or debug mode.

Place an `effectButtonType` in `starbase_view` → `defenses_tab` outside the repeating rows. Preserve the current [ESS 4K layout](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui) and access to the Bureau. Ship the window change in DPM_EXP. Keep the heading, capacity counter, upgrade and disband buttons, platform list and queue unobstructed.

## Label controls

When the Design Labels menu opens, enumerate the player's current designs with `every_owned_design` filtered by `is_ship_size = military_station_small`. Show the total number of designs and separate counts for each label. Opening or reopening the menu only refreshes these counts. Labels apply to the empire's designs even when the player opens the menu at a single starbase.

| Menu button | Action |
|---|---|
| Assign (12) and (8) | Automatically select two distinct designs without relying on names or save IDs. If fewer than two qualify, display a message and leave the state unchanged. |
| Check labels | Recount and display all three counters without changing flags. |
| Swap labels | Exchange the labels on the same pair. If a label is missing or duplicated, or both are on one design, explain the problem and leave the state unchanged. |
| Clear labels | Remove only DPM_EXP test flags from current designs. |
| Close | Return to the starbase window without further changes. |

Refresh the counters after assigning, swapping or clearing labels. Exclude a general label editor, automatic construction, design editing, automatic label recovery and changes to the player's orders.

## Interface checks

Temporarily add distinct short markers to the localization keys `BUILDABLE_SHIP_NAME`, `buildable_ship_full` and `UPGRADING_BUILD_OBJECT`, preserving the original substitutions. Determine which keys the game actually uses. Other windows may show these markers while the experiment is enabled.

Use scripted localization to test whether the current design flag can be read directly or via the design of a specific platform. Distinguish missing design context, an unlabeled design and the labels `(12)` and `(8)`. Do not derive numbers from row position. Check the available designs list, new platform orders and existing platform upgrades separately.

## Test procedure

1. Before launching the game, check file structure, descriptors, encoding and keys in both languages, preserved substitutions and conditions for flag operations. Trace the button to the menu and all five actions. Check the package for unintended working files.
2. On a copy of a game with at least two designs, pause and open Defenses → Labels. Check button placement, access to the standard controls and the Bureau, initial counts and the Close button. Reopen the menu and click Assign (12) and (8). Expect one design per label. The other designs should have no number.
3. Close the menu and order both marked platforms at the same starbase through Defense Designs. Compare the list and queue. Reopen Labels, click Swap labels, close the menu and check existing and new orders. Check the upgrade row separately if available.
4. After reloading the test save and after editing and saving a design under its original name, click Check labels before reassigning. If a platform already exists, also observe what happens after upgrading it.
5. Click Clear labels. The design total should stay the same, both label counters should return to zero and the names should remain unchanged. The localization markers disappear after disabling the mod and restarting the game.

## Evaluation

For each display location, record whether the marker appears, whether the design is accessible and whether the numbers follow the designs on swap and clear. Success in the queue requires two rows to show the correct distinct numbers at once and respond to a swap. If only markers appear or numbers appear only in the mod menu, queue display remains unconfirmed. Evaluate flag persistence after editing separately. Discuss the results with the user before further development.
