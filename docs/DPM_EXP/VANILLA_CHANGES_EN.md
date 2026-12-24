# DPM_EXP 0.0.2 — Affected vanilla objects

## Contents

- [Starbase window](#starbase-window)
- [Localization](#localization)
- [Game functions](#game-functions)

## Starbase window

Stellaris 4.6.2 (`v4.6.*`) · [Русская версия](VANILLA_CHANGES_RU.md)

The [mod file](../../DPM_EXP/mod/interface/zzz_dpm_exp_starbase_view.gui) overrides only the `starbase_view` template in `interface/starbase_view.gui`. It retains the [ESS 4K version](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui) with the Bureau. A 120 × 50 button named `dpm_exp_labels` follows `starbase_tab_header` in `defenses_tab`, using `GFX_tiling_button_standard` and `font_text_14`. The layout is unchanged since 0.0.1.

Dependencies supply `starbase_side_view`, the `starbase_view_buildable_ship_list_entry` list entry and the `starbase_view_build_queue_list_entry` queue row. The experiment checks both `title` and `name` without changing their layout.

## Localization

The [Russian](../../DPM_EXP/mod/localisation/replace/dpm_exp_build_l_russian.yml) and [English](../../DPM_EXP/mod/localisation/replace/dpm_exp_build_l_english.yml) versions override six global keys. Each original string follows a prefix and `[This.dpm_exp_label].[Root.dpm_exp_label].[From.dpm_exp_label]`.

| File without language suffix | Key | Prefix | Substitutions |
|---|---|---|---|
| `main_2` | `BUILDABLE_SHIP_NAME` | `A/` | `$TYPE$` |
| `biogenesis_bioships` | `buildable_ship_full` | `B/` | `$TITLE$\n§t$NAME$§!` |
| `main_2` | `BUILD_SHIP` | `N/` | `$NAME$` |
| `main_1` | `UPGRADING_BUILD_OBJECT` | `U/` | `$OBJECT\|Y$` |
| `main_2` | `BUILD_UPGRADE_FLEET` | `F/` | `$FLEET\|H$` |
| `megacorp` | `UPGRADES_TO` | `T/` | None |

The menu references `CLOSE`, `military_station_small_plural` and `STARBASE_OPEN_DEFENSE_DESIGNS` unchanged. Prefixes may appear in other windows. Only `A/` in the design list was confirmed in 0.0.1. Key use in each field requires in-game verification.

## Game functions

- The [button](../../DPM_EXP/mod/common/button_effects/dpm_exp_labels.txt) opens [event](../../DPM_EXP/mod/events/dpm_exp_labels.txt) `dpm_exp.1` for the player via `from`. The picture is the built-in `GFX_evt_space_station`.
- The [effects](../../DPM_EXP/mod/common/scripted_effects/dpm_exp_labels.txt) use `every_owned_design` and `random_owned_design` filtered by `is_ship_size = military_station_small` from `common/ship_sizes/00_ship_sizes.txt`. Temporary targets `dpm_exp_next_12` and `dpm_exp_next_8` use `save_event_target_as` within the menu event chain. Closing the menu clears the counters and result code.
- `save_global_event_target_as` and `clear_global_event_target` change only `dpm_exp_design_12` and `dpm_exp_design_8`. These references are global within the single-player test game. All 0.0.1 flag operations have been removed.
- [Conditions](../../DPM_EXP/mod/common/scripted_triggers/dpm_exp_labels.txt) check `exists`, `is_scope_type` and `is_same_value`. [Dynamic text](../../DPM_EXP/mod/common/scripted_loc/dpm_exp_labels.txt) distinguishes a direct `design` from a ship's design via `ship → design`. These checks leave designs and orders untouched.
