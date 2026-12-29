# REF 0.0.43 — editor tools

## Contents

- [Editor build](#editor-build)
- [Editor checks](#editor-checks)
- [Archived build](#archived-build)
- [Inputs and outputs](#inputs-and-outputs)
- [Verification](#verification)

[Русский](README_RU.md) · [Current build](../../../docs/RBG_SSM_4K_REF/README_EN.md) · [Approved specification](../../../docs/RBG_SSM_4K_REF/TZ_GENERATION_EN.md)

## Editor build

Run from the repository root. Tested on Python 3.14.11 with the existing [Stellaris_Parser](../../Stellaris_Parser/pyproject.toml) dependencies including `jsonschema==4.26.0`. The tools install nothing. Parser and Document_Package sources come from the repository. The build is independent of the 0.4.0 builder and earlier runs.

Use a Python environment with the parser dependencies available. This run added the directory containing the existing `jsonschema` installation to `PYTHONPATH` for the commands only. A Python environment with those dependencies installed needs no extra path.

The [profile](profile.json) defines the game path, codes and order. The [rules](editor_rules.json) describe coverage and limits for 4.6.2. The [reviewed conditions](rule_index_462.json) store condition tree hashes and named triggers. A condition change requires reviewing the corresponding game procedure. Do not refresh these hashes automatically.

The [reader](dictionary.py) uses ordered JSON from the shared parser. The [data builder](editor_data.py) owns only 189 dictionary files under `common/inline_scripts/rbg_ssm_4k_ref/`. Use `--game` to override the Stellaris directory. The [binding generator](editor_bindings.py) independently writes five files under `common/scripted_effects/` and `common/scripted_triggers/`. They cover cell addresses, equipment indices, reference traversal and slot calls to shared procedures. Both tools leave the interface and handwritten procedures untouched.

The [editor binding generator](editor_ui.py) reads the REF dictionaries and produces 98 files. Thirty-one text files cover service designs, addresses, reserves, button handlers, text selectors, icons and localization. The generator produces 60 DDS files for 30 reserves from [two source images](../templates/reserve/). Seven more DDS files contain [six shared modifier icons](templates/reserve/) and the warning sign. Window layouts, shared commands and translated phrases remain separate.

Regular builds read the prepared DDS files. When the lock artwork or operation marks change, rebuild the six modifier inputs by running `./Instruments/RBG_SSM/ref_ui/export_reserve_modifiers.ps1` in PowerShell from the repository root. The [exporter](export_reserve_modifiers.ps1) uses the Windows `System.Drawing` library, the [source PNG](../../../docs/RBG_SSM_4K/artwork/rbg_ssm_4k_reserve.png) and the header of `../templates/reserve/modifier.dds`. Follow this with the regular `editor_ui.py` build.

[Defense bindings](defense_bindings.py) generate `defense_bindings.txt` and extend the buttons, text selectors, icons and localization. The [model](tests/test_runtime.py) runs tab commands and checks counts by revision, the catalog limit, replacement across templates and protection against duplicates and orders. The [UI checks](tests/test_ui.py) cover both tab layouts and group sizes. Caption lifetimes in the engine and memory usage require in-game verification.

In 0.0.31 the level bindings use the REF `levels/` dictionary. Tests cover 11 hulls, an empty template, installed and planned equipment, the ring condition, owner modifiers and rounding. Separate tests evaluate button conditions without a country scope and temporary fields. The model does not reproduce the engine’s internal tooltip evaluation order.

In 0.0.32 the [dictionary generator](dictionary.py) routes level cards through a [reader](../../../RBG_SSM_4K_REF/mod/common/inline_scripts/rbg_ssm_4k_ref_readers/rbg_ssm_4k_ref_defense_level.txt). The [validator](verify_editor.py) checks the arguments of each expanded call against the pair `HULL` and `CAPACITY`. The model alone accepted extra parameters. The Hamkad test expects a cap of 230.

In 0.0.33 the [price bindings](price_bindings.py) add `price_bindings.txt` using the [registry](registry_bindings.py) resource order. Both windows remain hand-authored. The model runs nine actions for each of ten columns and covers a zero price, access outside the catalog, a shared order lock, reverting to the original price and a mixed quote. Geometry and texture checks read the files. Opening the window and returning to the editor require the game.

In 0.0.34 the [optional read test](tests/test_runtime.py) evaluates every `AND` and `OR` branch in the session and revision checks. It checks for unnecessary reads across 30 slots, empty and changed records, mismatched families and slots, a missing planet or a lost reference. The [interface test](tests/test_ui.py) checks price tooltip keys in both languages.

[Registry bindings](registry_bindings.py) run as part of `editor_ui.py`. Inputs are 30 positions and ten resource names from the [data schema](../../../docs/RBG_SSM_4K_REF/TZ_DATA_EN.md). Outputs are shared calls in `registry_bindings.txt` and two commands, `registry_plan.txt` and `registry_commit.txt`. The [model](tests/test_runtime.py) populates the defense draft fields and runs the game save scripts. It checks replacement, price reuse, deletion, slot changes, late order locks, duplicates, a full registry, damaged fields and unchanged persistent state on refusal.

[Denials and skip reasons](editor_feedback.py) use the result of `equipment_pass`. The `feedback` effect checks catalog cards and selected items once per update. `ui_stop` controls availability, `ui_detail` holds the row explanation and `ui_skipped` counts rows with code 10. Scripts evaluate station conditions. Localization reads country fields. Reason IDs last only until the next calculation.

The model compares card availability to the selection action for three families and checks conflicts, removal at 300 units, reordering, skips alongside a blocking error and slot changes. Interface tests check columns, button heights, checkbox bindings, local condition coverage and both languages.

[Nine handwritten scripts](../../../RBG_SSM_4K_REF/mod/common/inline_scripts/rbg_ssm_4k_ref_readers/) select the fields needed by each handler. The card's `script` selects a file using `$READ$`. The tools read complete cards through the shared parser. When changing a handler's parameters, update its reader script as well. Component values stay in the dictionary.

```powershell
python -B -X utf8 Instruments/RBG_SSM/ref_ui/editor_data.py trial
python -B -X utf8 Instruments/RBG_SSM/ref_ui/editor_bindings.py trial
python -B -X utf8 Instruments/RBG_SSM/ref_ui/editor_ui.py trial
python -B -X utf8 Instruments/RBG_SSM/ref_ui/editor_data.py update
python -B -X utf8 Instruments/RBG_SSM/ref_ui/editor_bindings.py update
python -B -X utf8 Instruments/RBG_SSM/ref_ui/editor_ui.py update
python -B -X utf8 Instruments/RBG_SSM/ref_ui/editor_data.py check
python -B -X utf8 Instruments/RBG_SSM/ref_ui/editor_bindings.py check
python -B -X utf8 Instruments/RBG_SSM/ref_ui/editor_ui.py check
```

Review the `trial` output first. Mode `update` writes only changes to `RBG_SSM_4K_REF/mod/`. Mode `check` compares package bytes. Each run creates a unique directory under `TMP/RBG_SSM_4K_REF/` with a `report.json` report. The data builder also writes `inputs/`, `catalog.json` and `labels.json`. The last file lists differences and missing keys in Localisation_Base. Sorting uses vanilla names.

## Editor checks

```powershell
python -B -X utf8 Instruments/RBG_SSM/ref_ui/tests/test_editor.py -v
python -B -X utf8 Instruments/RBG_SSM/ref_ui/tests/test_runtime.py -v
python -B -X utf8 Instruments/RBG_SSM/ref_ui/tests/test_ui.py -v
```

The [script verifier](verify_editor.py) expands packaged references for all 30 slots and checks depth, conditions and reader parameters. It also runs as part of `test_runtime.py`. The [fixtures](tests/fixtures/4.6.2/) come from the [approved 4.6.2 tables](../../../docs/RBG_SSM_4K_REF/CATALOG_462_EN.md) independently of the generator. `test_editor.py` compares cards and tests rejection of bad data. The model executes a subset of scripts with supplied game check results. The [interface check](tests/test_ui.py) matches controls to layout, expands commands and checks row dimensions and links in both languages. Editor scenarios execute button logic and verify writes, navigation, protection and refresh. The user verifies station entry and rendering in game.

The [status line test](tests/test_runtime.py) evaluates `potential` for a station, an outpost, a change of owner and missing targets. It then evaluates the text on country data without access to button targets. The interface check covers the placement of all three variants and tooltip bindings in both languages.

The model executes the launch button in station scope, resolves targets and checks station loss, ownership changes and the ring planet. Component visibility in this scenario comes from test inputs. The argument check compares expanded calls to placeholders in the definitions. Other checks cover both selector types, zero and missing counts, the heading and icon bindings. The user verifies launch in Stellaris.

For each container, the [layout check](tests/test_ui.py) counts one graphic per direct `effectButtonType`, one more for each `buttonText` and one for each immediate child container. The estimate must be < 1024. This is a [project safeguard](../../../docs/RBG_SSM_4K_REF/CHANGELOG_EN.md#0026--editor-crash-and-window-dragging). The parent and label layer are checked separately.

In 0.0.35 and 0.0.36 the checks for references to two shared resource icons passed, but Stellaris reported 30 missing pairs at startup. The [icon specification](../../../docs/RBG_SSM_4K_REF/TZ_EDITOR_ICONS_EN.md#in-game-acceptance) records the in-game results.

In 0.0.36 the [defense bindings](defense_bindings.py) use one `GFX_text_rbg_ssm_4k_ref_defense_class` sprite with the same sheet and frame count as `GFX_ship_class_medium`. The [interface test](tests/test_ui.py) requires explicit inline frame numbers in both localizations, `£rbg_ssm_4k_ref_defense_class|27£` for platforms and `£rbg_ssm_4k_ref_defense_class|26£` for cannons. The `default_frame` check in 0.0.35 missed both columns rendering the first frame.

Since 0.0.37 the [icon test](tests/test_ui.py) checks 180 resource references against 60 named DDS files, compares each file with its source image and checks 240 modifier references against six shared DDS files. The two reserve directories should contain 66 files with eight distinct designs. Check the game logs to verify icon loading.

In 0.0.38 the [runtime model](tests/test_runtime.py) tests fleet occupancy by hull size and exact design counts, ships outside the template, the half-slot threshold in both directions, zero capacity, over-cap fleets, saving and clearing warnings. The test supplies native occupancy independently of the fleet count. The [interface test](tests/test_ui.py) checks substitutions in both languages. Native readings and rendering require an in-game check.

In 0.0.39 the [generator](quote_bindings.py) connects quote fields to the equipment dictionary and defense registry. The [model](tests/test_runtime.py) compares the mixed template in the editor and on the station, tests all 30 slots, busy reserves, 11 resources, rounding once and invalidation after input changes. The test supplies the fleet and design references. Engine scopes and stored results require an in-game check.

In 0.0.40 the [menu generator](menu_bindings.py) connects three groups of ten hulls to saved slots. The [model](tests/test_runtime.py) checks missing station context, first and repeated registration, visibility, duplicates, stale quotes, amounts and duration, cleanup and protection of occupied slots. Check the native menu, ship designer, engine rounding and logs in game.

In 0.0.41 the [tests](tests/test_runtime.py) verify all 30 hull and design key pairs. Both registration commands in `grant_order` must receive the complete `DESIGN` parameter. The model checks technology scope, the one-operation limit in `modifier`, remaining quantities and duration correction at five decimal places. Check registration in game by refreshing the station with an existing saved template.

In 0.0.42 the [test](tests/test_ui.py) `test_template_icon` checks all 30 hulls against frame 71. The two prepared files `rbg_ssm_4k_ref_classes_medium.dds` and `rbg_ssm_4k_ref_classes_small.dds` reside in the [REF package](../../../RBG_SSM_4K_REF/mod/gfx/interface/icons/) alongside other static artwork. Their [bindings](../../../RBG_SSM_4K_REF/mod/interface/zz_rbg_ssm_4k_ref_ship_classes.gfx) and artwork are outside the 98 generator outputs. They come from the [SSM 4K sheets](../../../RBG_SSM_4K/mod/gfx/interface/icons/) for concept 02, Station. Check frames 1–70 and 71 separately against the 30 December 2026 snapshot digests. When changing the base UI, verify the dimensions and original frames before updating the reference.

In 0.0.43 the [order generator](order_bindings.py) emits bindings for all 30 hulls, total checks, group and slot mapping and defense creation. The [model](tests/test_runtime.py) checks group order, installation of 300 units, both empire limit transitions, missing defenses, quote protection and duplicate events. With one shipyard installed, the second shipyard and an academy at a 10% discount and double speed cost 135 alloys and take 270 days. The order protection test raises capacity from 15 to 60 and must retain both paid shipyards. A station with the same stockpiles and no queued order recalculates the balance. Test actual payment, cancellation, station binding and message delivery in game.

The [script verifier](verify_editor.py) also requires each definition in `scripted_effects` and `scripted_triggers` to begin with a single `optimize_memory` directive. For generated definitions use `shared_template` from [editor_bindings.py](editor_bindings.py).

## Archived build

The following commands apply only to the [0.0.21 archive](../../../docs/RBG_SSM_4K_REF/archive/0.0.21/README_EN.md). Archive writes are disabled.

```powershell
python -B -X utf8 Instruments/RBG_SSM/ref_ui/build.py trial
python -B -X utf8 Instruments/RBG_SSM/ref_ui/build.py check
python -B -X utf8 Instruments/RBG_SSM/ref_ui/verify.py
```

- `trial` builds a trial set without writing into the mod.
- `check` compares bytes and exits with an error on differences.
- `verify.py` independently parses the distribution and checks the scripts.

## Inputs and outputs

The [project rules](../../../docs/RBG_SSM_4K_REF/TZ_GENERATION_EN.md#repetitive-code) separate data from actions. The [profile](profile.json) fixes C and the two Russian-name display sequences from the [4.6.2 reference](../../../docs/RBG_SSM_4K_REF/CATALOG_462_EN.md). Review the profile if membership, station family tests or order change. The [reader](catalog.py) requests game file parsing and expansion from the shared parser, reads JSON and checks 113 definitions and 118 variants. Game scripts feed only the dictionary.

[Bindings](bindings.py) consume prepared REF records. [Reachable positions](../../../docs/RBG_SSM_4K_REF/RESEARCH_COUNTRY_LABELS_EN.md#binding-counts) allow any order-preserving filter and independent folding. The 156 possible starts share 81 pairs of name and icon rules. The tool produces 11 files.

- Six sets of constants in `common/inline_scripts/rbg_ssm_4k_ref/probe12/`. Letters `s/r/d` identify station families and `0/1` indicate full or trimmed lists.
- One `rbg_ssm_4k_ref_probe12_bindings.txt` each under `common/button_effects/` and `common/scripted_loc/`.
- `interface/rbg_ssm_4k_ref_probe12_icons.gfx` and two `rbg_ssm_4k_ref_probe12_bindings_l_*.yml` files.

Updates exclude `.gui` files, events, shared procedures, test controls and cards for `.101` and `.102`. Each run creates a subdirectory of `TMP/RBG_SSM_4K_REF/probe14/` for inputs and checksums. The builder writes `report.json` and also `trial/` in trial mode. No earlier run is required.

## Verification

The check reads dimensions from each DDS header. If the game library contains `workshop/content/281990/3846408463`, it also checks Proper 4K UI files at the same relative paths. It reports a skipped override check if the directory is missing. All 156 fields must fit the textures. The model checks height and selection logs before clearing temporary variables. Keep parameters such as `$COL$` outside quoted catalog logs because the game shifted substitutions in 0.0.15.

The verifier checks `x`, `y` order in list controls and matches each localized lookup to its fully qualified country text rule. For all scripted effects in the test bench, the verifier rejects unescaped opening brackets in `log` and messages that mix variable lookups with script parameters. A separate case folds and expands all sections while the second half of C=27 is missing.

For `.103` the verifier checks native widgets in both windows, option keys and the name binding across each row, tooltip and price title. The reset model checks that design references are cleared and rejects attempts to remove undefined targets, including on a second reset.

For `.105` the model filters a supplied sequence, checks references, reverses the expected columns separately, verifies initial selection and logged positions, pages through both columns, selects rows and tests K=31 separately. Inputs include mixed and single-type sequences, unrelated ships and designs with a different owner type. Compare purchase order [in game](../../../docs/RBG_SSM_4K_REF/archive/0.0.21/README_EN.md#design-order-105).

[Verification](verify.py) reads shipped scripts and checks call depth, identifiers, bindings, coordinates, localization and textures. A model executes the subset of commands for `.104` and reset in memory. It checks both columns, selection, folding, missing halves of C=27, closing and reopening. It does not render windows. The user conducts the [in-game check](../../../docs/RBG_SSM_4K_REF/archive/0.0.21/README_EN.md#catalog-104).
