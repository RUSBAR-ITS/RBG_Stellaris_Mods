# RBG_SSM_4K_REF 0.0.1 — two-row probe

## Contents

- [Goal](#goal)
- [Scenario](#scenario)
- [Connection and checks](#connection-and-checks)

[Русский](TZ_TWO_ROWS_RU.md)

## Goal

Test whether two shared `defined_text` functions can select a vanilla module name and icon from a row reference on Stellaris `v4.6.*`. Only Shipyard and Anchorage are in scope.

## Scenario

1. In a single-player game, `event rbg_ssm_4k_ref.1` opens a standalone window with two rows. Shipyard is first, Anchorage second.
2. Compare two existing star systems by reference using `is_same_value`. Leave both systems untouched and create no game objects. Two temporary references identify the components, two more identify the rows.
3. Swap changes row bindings in the open window. Names and icons move together and another click restores their original order. Keep the layout and localization unchanged. Log diagnostic information.
4. Closing the window clears the probe’s references. Leave drafts, construction and resources untouched. Full catalogs, scrolling and addition rules are out of scope.

## Connection and checks

Use a standalone mod under `RBG_SSM_4K_REF/mod` and its own `RBG_SSM_4K_REF.mod` in the Stellaris user mod directory. Keep release 0.4.0, its launcher entry and playsets unchanged. Check syntax, references, both languages, both orders, repeated swaps and cleanup. The player verifies rendering, live refresh, closing and reopening in game.
