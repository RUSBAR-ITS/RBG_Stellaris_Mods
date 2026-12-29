# Building the RBG_SSM editor

## Contents

- [Inputs](#inputs)
- [Build and checks](#build-and-checks)
- [ESS 4K variant](#ess-4k-variant)
- [Stations 0.4.0](#stations-040)
- [Stations 0.3.6](#stations-036)
- [Station test 0.3.2](#station-test-032)
- [Manual design save test](#manual-design-save-test)
- [REF alloy table](#ref-alloy-table)

[Русский](README_RU.md) · [Editor specification](../../docs/RBG_SSM/TZ_EDITOR_EN.md)

## Inputs

Run from the repository root with Python 3.12+ and the [Stellaris Parser](../Stellaris_Parser/README_EN.md) dependencies. In the [profile](profile.json), `catalog` defines six standard designs and the first six 4K codes. The `equipment` section specifies 4K sources, resources and test limits.

`sources.py` requests ordered window data, `icon` fields and sprite definitions from the shared parser. The current run stores JSON in `TMP/RBG_SSM/inputs/`. The tool reads these files to verify textures and locate insertion points in the original window. `records.py` generates constant-index operations. `build.py` connects controls, actions and text substitutions. Authored effects, triggers, interface translations and the descriptor live in the mod itself.

## Build and checks

```powershell
python -B Instruments/RBG_SSM/build.py --trial
python -B Instruments/RBG_SSM/build.py
python -B Instruments/RBG_SSM/check.py
```

The first command writes generated files to `TMP/RBG_SSM/trial/`. The second updates them under `RBG_SSM/mod/`. The build leaves the external registration file untouched. The check rebuilds a trial copy and compares it with the distribution.

`check.py` runs the subset of conditions and effects used by this editor in a player data model. It simulates transfer of the first record through JSON. Verify rendering, actual scopes and the engine save format [in game](../../docs/RBG_SSM/README_EN.md).

## ESS 4K variant

Use `--4k --trial --stations` for the [current 0.4.0 release](#stations-040). Stage [archived release 0.3.0](../../docs/RBG_SSM_4K/README_EN.md#version-030) in `TMP` using `--4k --trial`. The 4K command stops before writing when `--trial` is missing to protect the release. Reserve strings come from `templates/trial_l_english.yml` and `templates/trial_l_russian.yml`.

**Archived build limitation.** After promoting 0.4.0, the command without `--stations` reads the 0.4.0 `descriptor.mod` and `common/scripted_triggers/rbg_ssm_4k_orders.txt` from the main release. These two files differ from the archived 0.3.0 distribution. The commands below without `--stations` are historical references. Use the [station build commands](#stations-040) for 0.4.0.

The four DDS files in `templates/reserve/` are the permanent icon inputs for `reserve.py`. A regular build uses them directly. After replacing the [source PNG](../../docs/RBG_SSM_4K/artwork/rbg_ssm_4k_reserve.png), run `./Instruments/RBG_SSM/export_reserve.ps1` from the repository root in PowerShell. The script uses the Windows `System.Drawing` library and writes only the texture inputs. `check.py` verifies sizes, alpha, grayscale correspondence, sprite names and all 16 modifier paths.

In [0.1.8](../../docs/RBG_SSM_4K/TZ_PLATFORM_TECH_PRICE_EN.md), the `platform` profile specifies inputs and rounding steps. `platform_parts.py` obtains definitions through Stellaris Parser and stores JSON in `TMP/RBG_SSM/4k/inputs/equipment/platform/`. Weapon power comes from `weapon_components.csv`. For each resource, `platform_price.py` groups parts of equal price and power draw. Section eligibility is checked with component unlocks. Each remaining alternative costs less and draws less power than the previous one. The search skips branches when even the highest possible total cannot improve the result. Temporary country variables are cleared after calculation.

In [0.1.9](../../docs/RBG_SSM_4K/TZ_PLATFORM_ORDER_EN.md), `platform_parts.py` also reads the standard `ion_cannon` and `ION_CANNON_CORE` from shared parser JSON. `platform_price.py` generates independent rates for each type. `defense.py`, `economy.py` and `orders.py` combine shortfalls, a 10-resource quote, duration and delivery by selected design reference. `check_price.py` compares resource maxima with a slot model. `check.py --4k` exercises the Khamkad order, rejections and duplicate completion without reading a user save.

The regular `check.py --4k` command runs `check_price.py` with the [4.6.2 fixture](tests/fixtures/platform_4_6_2.json). The test independently combines slots and compares the result with the emitted effects. Builds and tests need no personal save file. The research filter covers 113 identifiers for 112 component technologies plus one extra section unlock path.

In 0.1.5 `defense.py` creates two catalogs, composition and a calculation for [defenses](../../docs/RBG_SSM_4K/TZ_DEFENSE_LAYOUT_EN.md). The four shared lists are checked for 73 rows of each type and a 1,024-graphic boundary per container. Composition titles stay in the scroll owner above the row frames. `defense_test` distinguishes ship references from design references. Names need an instance of the exact design and only units at the selected base count. The [calculation](../../docs/RBG_SSM_4K/TZ_DEFENSE_QUOTE_EN.md) uses the `defense` profile and shared parser for hull fields and constants. `inputs/equipment/defense_sizes.json` contains the required fields. Installed modules and buildings use the parsed catalog. Capacity is `ceil((level + modules + buildings + owner_add) × (1 + owner_mult))` with a lower bound of zero. Station ship readings are for comparison. The product of native usage fraction and capacity is compared to built defenses. A difference of at least 0.5 slots triggers a warning.

`verify_script_bases` rejects nonnumeric `base` fields in emitted script values. The Stellaris 4.6.2 model evaluates `NOT` as `NOR` and handles `NAND` separately. In `defense_catalog_test` the owner has units of 13 designs but the selected station has no defenses. The test checks names and 0 → 49 slots for five selected designs. In `defense_test` same-name designs count separately. It also checks stale references and comparison against the occupied fraction. The 31-platform, 7-cannon case checks 87 slots and 1.63059 work. The 154 → 173 Deneb case checks a capacity of 552 and 0.35612 work. The model truncates duration divided by speed to five decimal places before multiplying by quantity. Equipment time and price are separate from defense work.

In [0.0.24](../../docs/RBG_SSM_4K/TZ_AUTO_DESIGNS_EN.md), `station.py` constructs icon 02 and adds it to two class sheets in the local build. Check `proper_4k` in `profile.json` before running. The build requires installed Proper 4K UI (3846408463) with `interface/icons.gfx` and both 70-frame sheets. The module uses the profile to read the inputs and stops on unsupported DDS dimensions or format. The [local build specification](../../docs/RBG_SSM_4K/TZ_AUTO_DESIGNS_EN.md#template-icon) records the project’s condition for publishing the combined sheets.

`economy.py` generates separate tooltips for saved slots 01–10. On refresh it mirrors the numbers from `rbg_ssm_4k_q1_` through `rbg_ssm_4k_q10_` on that station ship for localization. Purchase checks and installation still read the starbase data. `verify_station_sheets` checks frames and gaps in the artwork. `order_summary` selects text according to the purchase condition. `all_slots_test` exercises all ten slots on two bases with independent and overlapping targets. The player checks rendering and the `This` scope in game.

The [0.0.23 layout](../../docs/RBG_SSM_4K/TZ_WRAP_EN.md) sets the 1440 × 1944 window size and centering in `templates/editor_window.gui`. Coordinates from `build.py` and `panel.py` scale by 1.8. A 65-unit row pitch gives 117 pixels and a 62 × 62 icon field gives 112 × 112 pixels. `verify_editor_window` checks placement at both resolutions, the toolbar, the confirmation prompt and footer. `verify_scroll_lists` checks name field sizes (450 × 112 and 698 × 59), `multiline = yes`, `vertical_alignment = center`, row separation and full row counts for both catalogs, composition and estimate. The player checks icon rendering, wrapping and dynamic names in game.

The [0.0.18 window check](../../docs/RBG_SSM_4K/TZ_WINDOW_EN.md) verifies placement at both 4K resolutions, header clearance, event and option bindings, individual backgrounds and `scroll_wheel_factor = 16` in each list. The model executes the option effects and the `after` cleanup. Mouse and keyboard handling need in-game tests.

Since 0.0.19, `verify_diplomatic_widgets` compares both portraits and the flag with vanilla `DiplomaticEventWindow` and checks each sprite type in the game files. The native view also initializes hidden widgets. The model runs the `previous` and `new` effects without a session, after losing the base and following an ownership change. Each case must leave state unchanged.

Since 0.0.20 the check recursively compares names, nesting and types of native window and option widgets with `interface/diplomacy_event_view.gui`. It checks scrollbar definitions in `interface/core.gui` and verifies that `alien_message` has height and lies outside the visible area. The model separately exercises six `prev` conditions and one `owner` condition without a base because the game can evaluate nested conditions during window setup.

The [0.0.16 check](../../docs/RBG_SSM_4K/TZ_CAPACITY_EN.md) distinguishes template capacity `POSITIONS_4K` (300), catalog groups (77) and the selected base’s capacity. The model enforces a 100-iteration guard for `while` with `limit`. Installation reads `count` once from the shortfall variable. The 300-anchorage scenario checks the estimate and every slot written.

The four-list check counts graphic elements directly inside each container. An `effectButtonType` with `buttonText` counts as two. The 1,024 threshold comes from the [0.0.15 diagnosis](../../docs/RBG_SSM_4K/TZ_GROUP_ROWS_EN.md). Visible row geometry is checked separately from input routing and height changes in game.

```powershell
python -B Instruments/RBG_SSM/build.py --4k --trial
python -B Instruments/RBG_SSM/check.py --4k
python -B Instruments/RBG_SSM/build.py --4k --trial --no-reserve
python -B Instruments/RBG_SSM/check.py --4k --no-reserve
python -B Instruments/RBG_SSM/build.py --4k --trial --no-reserve --vanilla
python -B Instruments/RBG_SSM/check.py --4k --no-reserve --vanilla
```

The `ess_4k` profile section specifies the [source window](../../RBG_ESS_4K/mod/interface/zz_rbg_ess_4k_starbase_view.gui), output file, scale and fonts. The [descriptor](../../RBG_SSM_4K/mod/descriptor.mod), editor and order triggers, order effect and `on_actions` come from `RBG_SSM_4K/mod/`. [templates/4k](templates/4k/) holds the original editor effects, [editor event](templates/4k/events/rbg_ssm_4k_editor.txt) and both localisations. The generator applies the validation, labels and reserve rules to these four files once. The hull, section and design templates in `templates/` generate slots 01–10. Standard SSM is unnecessary for building 4K.

The [catalog generator](equipment.py) passes sources to the shared parser, uses its `inline_script` expansion and reads JSON under `TMP/RBG_SSM/4k/inputs/`. It checks 251 definitions, selects 77 regular starbase designs and resolves prices, durations, categories, conditional names and icons. Codes after the first six follow identifier order. Review changes to the set against the [inventory](../../docs/RBG_SSM/RESEARCH_CATALOG_EN.md).

`panel.py` generates four scrolling lists and references to vanilla textures. `build.py` inserts only the launch button in `starbase_view`. The [standalone window template](templates/editor_window.gui) receives the editor controls. `records.py` handles groups and quantities. `orders.py` creates ten designs, checks, demand calculations and installation at indices 1–300. The limit comes from `@rbg_ess_technical_capacity` in [ESS 4K](../../RBG_ESS_4K/mod/common/scripted_variables/rbg_ess_capacity.txt).

In `economy.py`, the total for 10 resources supplies the modifiers and refusal checks. The tooltip in `orders.py` subtracts the owner’s live stock on hover and renders up to five decimal places. In `profile.json`, `allowed_finish` includes `shipyard` and 13 approved components. Check native completion effects in the game.

For the [empire limit](../../docs/RBG_SSM_4K/TZ_EMPIRE_LIMIT_EN.md), `equipment.py` reads `empire_limit = 1` on buildings. `orders.py` counts the owner’s buildings including regular queues. During installation a temporary `rbg_ssm_4k_job_paid…` variable bounds demand by the last station quote. `economy.py` permits skipping a paid group only if the limit is now occupied. Purchase validation remains strict. The model also checks icon bindings after filtering and reordering.

Run the commands sequentially. Generation and checks share the JSON work directory. Builds live in `TMP/RBG_SSM/4k/`. Within each variant, point the launcher at `mod`. The check builds `verify` for byte comparison.

- In [0.2.5](../../docs/RBG_SSM_4K/TZ_025_EN.md) `records.py` clears selection after restoring a draft and deletes a row by its code. `orders.py` generates a message type and verifies paid items before notification. `check.py` tests missing index reads and delivery across all slots. Check sound, navigation and settings [in game](../../docs/RBG_SSM_4K/README_EN.md#trial-025).
- In 0.2.4 `orders.py` generates checks from queue conditions and the incompatible pairs. `panel.py` passes the ID from the filtered catalog or composition row. `build.py` guards actions and both save paths. All three builds use `templates/rules_l_*.yml`. The [in-game check](../../docs/RBG_SSM_4K/README_EN.md#trial-024) complements `equipment_rules_test`.
- The [0.2.3 test](../../docs/RBG_SSM_4K/README_EN.md#trial-023) covers logging, navigation and shortage amounts. `orders.py` passes the live `rbg_ssm_4k_missing` value to `defined_text`. The model checks amounts to five decimal places. Check native display and updates while paused in game.
- `platform_price.py` groups identical complete setup and frontier blocks by text. `build.py` shares repeated `potential` and `allow` bodies only if the definitions and calls reduce total size. Both groups use `optimize_memory`. To compare 0.2.3 with 0.2.2, expand `rbg_ssm_4k_price_part_*` and `rbg_ssm_4k_button_*` calls in place, removing the definition wrapper and directive. Calculations and button text should match byte for byte.
- `refinement_030` includes RB_ST and reserves. In `reserve.py` two resources start at 1 000 000 each. First open or load sets the issue flag. Native purchases and manual cancellation handle the charge and refund. On completion the script checks the payer bound to the base, processes installation and returns one unit. If the station link is missing, it checks the service ship owner for the issue flag before refunding.
- `refinement_030_plain` includes RB_ST without reserves. `refinement_030_plain_vanilla` omits both. The `--vanilla` flag removes checks for the missing RB_ST technology. The 4K UI dependencies still apply.
- In `platform_price.py` Soviet slots are evaluated by family. To prune power-limited branches the search uses the upper bound `p * power + sum(max(cost - p * draw))` at several nonnegative `p`. The `check_price.py` reference evaluates one slot at a time independently.
- The native queue does not expose the slot number. A reduced balance and a local pending defense signal from `used_defense_platform_capacity_percent` preserve the slot’s existing quote. The signal covers all local defenses. Check an ordinary platform on a different base, cancellation, loss of the base and the refund in the [trial](../../docs/RBG_SSM_4K/README_EN.md#trial-022).

The model runs distributed scripts with supplied station and country conditions. It checks skipping the refinery outside a nebula, Academy order, the empire limit, mixed discounts and speed, the origin's crystal exemption, Zro, repricing, stale orders and completion. Rendering, payment and daily queue progress require the [in-game checks](../../docs/RBG_SSM_4K/README_EN.md#in-game-checks).

## Stations 0.4.0

For [release 0.4.0](../../docs/RBG_SSM_4K/README_EN.md#stations-040), use the repository root and the same parser environment. The first variant includes RB_ST and reserves, the second disables reserves and the third also omits the RB_ST technology. All three require ESS 4K.

```powershell
python -B Instruments/RBG_SSM/check_station_catalogs.py
python -B Instruments/RBG_SSM/build.py --4k --trial --stations
python -B Instruments/RBG_SSM/check.py --4k --stations
python -B Instruments/RBG_SSM/build.py --4k --trial --stations --no-reserve
python -B Instruments/RBG_SSM/check.py --4k --stations --no-reserve
python -B Instruments/RBG_SSM/build.py --4k --trial --stations --no-reserve --vanilla
python -B Instruments/RBG_SSM/check.py --4k --stations --no-reserve --vanilla
```

The outputs under `TMP/RBG_SSM/4k/` are `stations_040/mod`, `stations_040_plain/mod` and `stations_040_plain_vanilla/mod`. The commands leave the connection, playsets and main folder `RBG_SSM_4K/mod/` unchanged. `--stations` enables `families.py`. The profile and `equipment.py` define three catalogues with shared codes. `templates/stations_l_english.yml` and `templates/stations_l_russian.yml` supply labels. `check_stations.py` uses the `check.py` model, parses requested `scripted_loc` entries with the shared parser on demand and checks routing, prices, restrictions and delivery. To verify the release, compare the file lists and contents of `stations_040/mod/` and `RBG_SSM_4K/mod/`.

The 0.4.0 tests cover selected components only, explicit zeros, changes to targets, total prices and local restrictions, 11 resources across 30 orders and maximum call depth. Reserve tests cover all 30 balances, a draft opened before payment, refunds to the payer and both cancellation and completion orders for two purchases of slot 10.

## Stations 0.3.6

In 0.3.6 the station model rejects any attempt to clear a missing planet target. The tests cover saving and cancelling on all three station types.

In 0.3.5 `orders.py` separates local ring conditions from template checks. `check_stations.py` checks ten buildings, both queues and save paths, a change of capital, recalculation, partial delivery and stale order rejection. On an eligible ring the reference selection requires 700 alloys, 900 rare crystals and 1,260 base days. The main variant contains 39,231,308 bytes, 2,592 controls and 11,795 `scripted_loc` definitions. The `verify_depth` estimate without sharing is 22,876,623 operations.

The 0.3.4 checks cover checkbox placement in the shared right list, the empty Modules column on a deep space citadel and saving selections with all slots occupied. The main variant contains 39,112,168 bytes, 2,592 controls and 11,795 `scripted_loc` definitions. The `verify_depth` estimate without sharing is 22,765,893 operations.

Comparison of the primary 0.3.0 and 0.3.3 variants using 4.6.2 data. Package size went from 23,928,936 to 39,246,976 bytes, button count from 2,587 to 2,666 and `scripted_loc` definitions from 5,218 to 11,831. The `verify_depth` estimate without sharing went from 22,148,757 to 23,761,636 operations. Maximum button depth remained 4 and the largest scroll container load remained 995 against a limit of 1,024. Reading all `.txt`, `.gui`, `.gfx` and `.yml` files as a dictionary of `utf-8-sig` strings in Python 3.14 gave 23.1 and 40.1 MiB in `tracemalloc`. This measures Python text storage. Stellaris memory usage requires equivalent in-game measurements.

## Station test 0.3.2

Run sequentially from the repository root in the same shared parser environment. The [in-game test](../../docs/RBG_SSM_4K/README_EN.md#station-test-032) uses only `target_032/mod`.

```powershell
python -B Instruments/RBG_SSM/target_probe.py
python -B Instruments/RBG_SSM/check_target_probe.py
python -B Instruments/RBG_SSM/check_station_catalogs.py
```

`target_probe.py` takes the tested release in `RBG_SSM_4K/mod`, shared hull templates, `profile.json` and `templates/target_probe/`. Output goes to `TMP/RBG_SSM/4k/target_032/mod`. The test builds `verify`, compares files, and checks GUI bindings and return conditions. The generator resolves `ring`, `a` and `b` from `LANES` before the game loads. The test reads the final `rbg_ssm_4k_grant` calls without further substitution, compares names and hulls with `global_ship_designs`, and checks the button states. `check_station_catalogs.py` separately reads shared parser data and checks catalogues and future quotes without changing the payload. The test commands leave the external descriptor alone.

## Manual design save test

Historical test for the 0.1.5 baseline. The 0.1.8 build omits this tool, whose version guard rejects the current descriptor.

Choose one [4K diagnostic](../../docs/RBG_SSM_4K/RESEARCH_MANUAL_DESIGN_EN.md) mode.

```powershell
python -B Instruments/RBG_SSM/manual_design.py
python -B Instruments/RBG_SSM/manual_design.py --connect
python -B Instruments/RBG_SSM/manual_design.py --restore
```

Without arguments the generator uses the 0.1.5 distribution, verifies the added scripts with `check_manual_design.py` and builds the 0.1.7 copy in `TMP/RBG_SSM/4k/manual_design_017/mod/`. Log indices are expanded at build time. Verification rejects leftover parameters and reproduces the transition from 13 to 14 designs. The model executes effect branches from the shared parser output. Engine scope delivery and localization resolution are outside the model.

`--connect` also points the external `RBG_SSM_4K.mod` to the experiment. Once the test is complete, `--restore` reconnects `RBG_SSM_4K/mod/`. Both modes check the original descriptor contents and leave playsets intact.

## REF alloy table

Run from the repository root in the same Python environment with the shared parser dependencies. The [full comparison](check_platform_alloys.py) runs the [generator](platform_alloys.py) first.

```powershell
python -B Instruments/RBG_SSM/check_platform_alloys.py
```

The command uses the `platform` section of the [profile](profile.json), reads the game definitions and compares the results against the SSM 4K 0.4.0 scripts and the [slot calculation](check_price.py). To generate without verification, run `python -B Instruments/RBG_SSM/platform_alloys.py`.

The `TMP/RBG_SSM_4K_REF/alloys/` directory contains input JSON in `inputs/`, the table in `table.json`, a summary in `generation.json` and trial scripts in `trial/common/`. The full comparison also writes `cases.json` and `comparison.json`. Consult these files after the command completes successfully. For price mismatches, see `mismatch.json`. The command performs no installation and never starts the game. [Specification](../../docs/RBG_SSM_4K_REF/TZ_PLATFORM_ALLOYS_EN.md) · [Results](../../docs/RBG_SSM_4K_REF/RESEARCH_PLATFORM_ALLOYS_EN.md)
