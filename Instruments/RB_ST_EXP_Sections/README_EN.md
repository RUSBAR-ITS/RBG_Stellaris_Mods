# RB_ST_EXP section generator

## Contents

- [Usage](#usage)
- [Sources and checks](#sources-and-checks)

## Usage

[Русская версия](README_RU.md) · [0.0.9 specification](../../docs/RB_ST_EXP/TZ_ALL_SECTIONS_EN.md)

Run from the repository root using Python 3.12 or later with the [shared parser dependencies](../Stellaris_Parser/pyproject.toml), including `jsonschema==4.26.0`. Check the Stellaris path in the [profile](profile.json). The first command builds a preview in `TMP/RB_ST_EXP/sections/mod/`. The second rebuilds the files and writes them to [RB_ST_EXP/mod](../../RB_ST_EXP/mod/).

```powershell
python -B Instruments/RB_ST_EXP_Sections/generate.py
python -B Instruments/RB_ST_EXP_Sections/generate.py --publish
```

The `--publish` option writes 13 section files and two `rb_st_exp_sections_l_*.yml` name files locally. Update the edict and technology descriptions and the descriptor versions separately.

## Sources and checks

On each run the [generator](generate.py) uses the [shared parser](../Stellaris_Parser/) to read definitions from the game and [the RB_ST 1.0.4 section snapshot](sources/RB_ST_1.0.4/common/section_templates/) and names from the game and `Localisation_Base/`. Russian names use the `replace` directory from Russian Localization Fix RE first, then its other translations and finally vanilla. Each run rebuilds the intermediate file `TMP/RB_ST_EXP/sections/sources.json`. The generator reuses game file paths, original slot layouts and object processing functions from [RB_ST_Hulls](../RB_ST_Hulls/). It can run without building RB_ST first.

The profile specifies section counts per type, the technology, the 20 A bonus and the 121 position limit for each grid. The [naming rules](localization.json) assign an adjective form to each original key. If the inventory, positions, models, mounts, costs or requirements differ from the sources, the build stops before writing mod files. It checks 43 keys, 170 upper slots, 22 sections with A slots and names in both languages. Run the [in-game checks](../../docs/RB_ST_EXP/TZ_ALL_SECTIONS_EN.md#checks) separately.

The 13 files in `sources/RB_ST_1.0.4/` are permanent inputs. They still have 60 A in each of 22 sections. The files in `RB_ST/mod/` already have 80 A as of 2.0.0. The `--publish` command updates only `RB_ST_EXP/mod/`. For release 2.0.0 the 15 output files and their keys use `rb_st_` and `RB_ST_` in place of `rb_st_exp_` and `RB_ST_EXP_` respectively.
