# RBG_SSM_4K_REF 0.0.3 — module visibility

## Contents

- [Goal](#goal)
- [Test catalog](#test-catalog)
- [Filling the window](#filling-the-window)
- [Scope and checks](#scope-and-checks)
- [0.0.4 amendment — call depth](#004-amendment--call-depth)

[Русский](TZ_VISIBLE_CATALOG_RU.md)

## Goal

Test whether one pass over an ordered catalog fills the rows without gaps. In the [two-row test](TZ_TWO_ROWS_EN.md) the player confirmed that the name and icon change together while the 0.0.2 window stays open.

Use the player's regular starbase in the capital system (`capital_scope.solar_system.starbase`). In single player, run the existing `event rbg_ssm_4k_ref.1` command. No map selection is required.

## Test catalog

Use `potential` from Stellaris 4.6.2 `common/starbase_modules/00_starbase_modules.txt` for visibility. All four entries require `is_normal_starbase = yes`. This temporary order tests the removal of the second entry.

| # | Module | Additional visibility condition |
|---|---|---|
| 1 | Shipyard (`shipyard`) | No built or queued `beastport` in the system. |
| 2 | Astro-Mining Bay (`astromining_bay`) | The owner has `civic_machine_astromining_drones`. |
| 3 | Anchorage (`anchorage`) | None. |
| 4 | Solar Panel Network (`solar_panel_network`) | The owner has `tech_solar_panel_network` and lacks `civic_machine_astromining_drones`. |

Restrictions in `possible`, including black holes and Dyson spheres for solar panels, do not affect visibility. Template selection and construction checks are outside this test.

## Filling the window

1. Extend the window to four fixed rows. Show visible modules on opening. Replace the swap button with one control that switches between “Full catalog” and “Filter by visibility” without reopening. The full catalog shows the four original entries for comparison.
2. Clear old row bindings before each fill. One bounded `while` loop visits the four entries in order. Each entry has one module identifier and one visibility rule. A shared handler binds each accepted module to the next free row. Skipping an entry consumes no row. The control mode accepts all entries in the same pass.
3. Retain the two shared name and icon functions. Row layouts contain no module-specific checks. Hide unused rows entirely, including their frames. System and star references only identify modules. Evaluate visibility on the actual starbase and its owner.
4. Log the mode and actual bindings in `game.log`. If the appropriate base or technical references are missing, clear the bindings, log the reason and keep the window closable. Release temporary test data on close.

## Scope and checks

Only the separate `RBG_SSM_4K_REF` 0.0.3 mod for `v4.6.*` and its launcher descriptor are in scope. Define the four entries by hand. The generator, full production catalog, buildings, scrolling, templates and orders are outside this test. Leave the working 0.4.0 mod, its descriptor, playsets and saves unchanged.

- Check parsing, references, both localizations, order and gap removal under different technology, civic and `beastport` combinations, repeated toggles, missing base and cleanup in a simulation.
- In TEST-1 or TEST-2 the player should see “Shipyard → Anchorage → Solar Panel Network”. The full catalog inserts “Astro-Mining Bay” second. Switching back moves the last two modules up with their icons and hides the fourth row. Test while paused, close and reopen, compare the window with `game.log` and check `error.log`.

## 0.0.4 amendment — call depth

In the `immediate` block of event `rbg_ssm_4k_ref.1`, run `rbg_ssm_4k_ref_open` followed by `rbg_ssm_4k_ref_fill`. Remove the nested fill call from `rbg_ssm_4k_ref_open`. Preserve operation order, filtering, layout, mode switching and cleanup.

Check every call chain from the event and the buttons. Limit each chain to four scripted effect calls. Repeat the catalog checks. After restarting the game, check for any `Max effects post init recursive depth` entry referring to REF and repeat the mode switch.
