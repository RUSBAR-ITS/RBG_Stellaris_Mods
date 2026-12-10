# PIF 2.1 builder reference

## Contents

- [Build for Stellaris v4.6.2](#build-for-stellaris-v462)
- [Rules for the five object families](#rules-for-the-five-object-families)
- [Variables and repeated fields](#variables-and-repeated-fields)
- [Report and acceptance](#report-and-acceptance)

## Build for Stellaris v4.6.2

Run the commands from the repository root in a Python 3.12 or newer environment with the Stellaris Parser dependencies installed. The builder reads the installed game's `common/` directory and `launcher-settings.json` manifest. [Parser dependencies](../../Stellaris_Parser/pyproject.toml) · [Entry point](../build-scripts/pif_run_all.py)

Build a new candidate from all five families:

```powershell
python -B Instruments/PIF_Build_Support/build-scripts/pif_run_all.py --game "E:/SteamLibrary/steamapps/common/Stellaris"
```

Verify the game definitions in the repository distribution:

```powershell
python -B Instruments/PIF_Build_Support/build-scripts/pif_run_all.py --verify PIF
```

`--game` defaults to the directory in the first command. Use `--config` to select a rules directory other than `Instruments/PIF_Build_Support/config/`. Passing `--profile` to this entry point selects the historical single-family builder. For the 2.1 release, use the command above without this option.

Each run, including verification, prints a separate `TMP/PIF_Build_Support/build-*/` directory. Successful generation produces a `PIF/` candidate there with game files, cover and descriptor. The cover and base descriptor come from the repository distribution. Exact game compatibility comes from the game manifest. Verification writes only a report. [Build and packaging](../build-scripts/pif_build.py)

`release_series.txt` selects the `X.Y` series. When preparing a fix after a playtest, record the version issued for that playtest in `previous_candidate.txt`. Within the selected series the builder takes the higher patch number from the distribution and the previous candidate, then adds one. The first version in a new series is `X.Y.0`. Rebuilding with the same inputs reproduces the same version. [Release series](../config/release_series.txt) · [Previous candidate](../config/previous_candidate.txt)

## Rules for the five object families

In each JSON profile, `source` selects a directory under the game's `common/`, `fields` assigns fields to their destination, and `hooks` specifies the call order. Fields assigned to `root` stay in the object definition. The table lists the scripts called by an ordinary object in order.

| Rules | Source directory | Inline scripts in call order |
|---|---|---|
| [buildings.json](../config/buildings.json) | `common/buildings` | `building_config`, `availability`, `economy`, `lifecycle`, `jobs`, `country_jobs`, `economic_modifiers`, `pop_modifiers`, `planet_state`, `tpm`, `ai` |
| [districts.json](../config/districts.json) | `common/districts` | `zone_slots`, `availability`, `economic`, `tpm`, `lifecycle`, `ai` |
| [jobs.json](../config/jobs.json) | `common/pop_jobs` | `swap`, `availability`, `pop_config`, `economy`, `planet_state`, `country_modifiers`, `pop_modifiers`, `economic_modifiers`, `tpm` |
| [zone_slots.json](../config/zone_slots.json) | `common/zone_slots` | `zs_config`, `availability` |
| [zones.json](../config/zones.json) | `common/zones` | `availability`, `zone_config`, `economy`, `tpm`, `lifecycle`, `ai` |

- **Districts.** The `mask` subtype matches the contents of `zone_slots`, `potential` and `show_on_uncolonized`. Its profile keeps fields in the object file and has an empty `hooks` list.
- **Zones.** A `bindings` rule links `max_buildings` and `planet_modifier/zone_building_slots_add` to one setting. When the modifier is present and `max_buildings` is omitted, the builder uses the game's `DEFAULT_MAX_PLANET_BUILDINGS_PER_ZONE`.
- **Zone slots.** `start` stays in the object definition. Inclusions and exclusions go to `zs_config`, and `potential` and `unlock` go to `availability`.
- **Buildings and jobs.** For blocks listed in `modifier_routing`, the destination depends on the block type and its contents. Mixed modifier blocks stay intact. If routing would reorder blocks with the same key, the builder keeps them together in `tpm`.

Each declared hook has its own `common/inline_scripts/pif/<family>/<object>/<category>.txt` file and a call in the object definition. An add-on can also override a hook whose file contains only a comment. See the [vanilla object inventory](../../../docs/PIF/AFFECTED_VANILLA_FILES_EN.md) for the full release contents.

## Variables and repeated fields

When moving an arithmetic expression into a separate inline script, the builder substitutes numeric constants declared in the source file and preserves references to global variables. For example, a local `@pop_assembly_ai_weight = 100` produces `@[ 100 * 1.5 ]` in `building_clone_vats/ai.txt`. The validator checks names in each hook file before expanding its calls and compares the result with the vanilla object.

In `scalars.json`, the `settings` and `literals` regular expressions match the entire field path. The former expose a number as a named setting and the latter preserve the original expression. The jobs profile lists configurable flags in `boolean_settings`. The files with default values live in `common/scripted_variables/`. [Shared rules](../config/scalars.json)

A variable name reflects the object, field path and conditions. `block_name_fields` and `block_name_references` distinguish blocks by identifier or vanilla reference. With `number_indistinguishable_blocks` enabled, settings in separate indistinguishable blocks receive suffixes such as `_1` and `_2` in expanded source order. Inserting an earlier block shifts the numbering.

Within a block, `repeated_fields` selects a rule by the family-qualified path. `sum` adds numeric contributions at the first occurrence. `last_number` and `last_boolean` retain the final assignment at its original position. A mixed `mult` with a computed script value preserves the expression and assignment order. [Cases and in-game controls](REPEATED_FIELDS_EN.md)

## Report and acceptance

The run's `report.json` records the game version, source object inventory (`sources`), classification issues (`classification`), repeat counts (`repeated_fields`) and verification results (`validation`) as each stage completes.

| Status | Meaning |
|---|---|
| `verified` | Object inventory, vanilla equivalence and extension point checks passed. The command returned exit code 0. |
| `unresolved` | Unknown or ambiguous definitions need review. During generation, `partial/` contains objects covered by the rules. Each entry in `classification` identifies the source, object, field and value. |
| `failed` | See `validation.findings` for mismatches or `error` for a read, configuration or packaging error. |

The validator expands inline scripts, substitutes variables and compares objects with vanilla under the documented transformations. An in-memory test add-on then marks every hook and gives each variable a distinct value. This detects missing calls, swapped scripts and incorrect bindings even where the vanilla numbers match. [Validator](../build-scripts/pif_check.py) · [Specification and acceptance results](TZ_PIF_BUILD_EN.md)

Run the regression tests:

```powershell
python -B -m unittest discover -s Instruments/PIF_Build_Support/tests
```
