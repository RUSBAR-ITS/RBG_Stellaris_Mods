# RB_ST Soviet hull generator

## Contents

- [Inputs](#inputs)
- [Build](#build)
- [Verification](#verification)

## Inputs

This tool builds the legacy 1.x hulls. For 2.0.0 and later, use the [section generator](../RB_ST_EXP_Sections/README_EN.md). Keep legacy hulls out of `RB_ST/mod/`.

The [profile](profile.json) defines the Stellaris source paths and the defensive and auxiliary slot counts for each hull position. The [generator](build.py) defines how objects are copied. The reference game version is Stellaris 4.6.2. [Specification](../../docs/RB_ST/TZ_SOVIET_HULLS_EN.md)

For `common/buildings/`, the generator reads definitions from the repository's Planetary Infrastructure Framework distribution. The profile records the path relative to PIF. PIF variables and inline script calls resolve when the game loads. For the Citadel Uplink, the build extends the conditions on its two tooltips. [PIF building definition](../../PIF/common/buildings/pif_22_biogenesis_buildings_building_citadel_uplink.txt)

Preparation uses the repository's Stellaris parser. It retains declaration order and repeated fields, reads the stock weapon statistics CSV and resolves localization entries by key. Russian sources are prioritized in the order of the Fix RE override directory, the rest of Russian Localization Fix RE and vanilla localization. Game script references remain in the definitions and are evaluated in their original scope. [Parser documentation](../Stellaris_Parser/README_EN.md)

The [localization rules](localization_rules.json) record grammatical agreement by component family and the suffixes registered for each hull in Stellaris 4.6.2. The inventory comes from that version's `logs/script_documentation/modifiers.log`. The generator also emits the short keys reported in `setup.log`. Russian component names use the initial letter in sentence case while preserving the rest of the wording. For entries missing from the project localization base, the generator checks the installed game's Russian localization.

## Build

From the repository root, in a Python environment with the shared parser dependencies, run

```powershell
python Instruments/RB_ST_Hulls/build.py
```

The build writes `TMP/RB_ST/hulls/sources.json` and stages game files in `TMP/RB_ST/hulls/mod/`.

Hull definitions, 43 section variants, equipment and their localization are generated from the snapshot. The edict, its localization and the GUI live separately in the mod. Apply slot count changes to the profile and keep them consistent with the specifications.

The country flag selects the hull offered in New Design for the ten original classes and all three citadel stages. The same flag selects the construction site for a new citadel. Each station follows the upgrade path chosen when construction began. The profile lists the definitions extended for buildings, bonuses and starbase rules. [Citadel specification](../../docs/RB_ST/TZ_DEEP_SPACE_CITADELS_EN.md)

## Verification

The verifier needs a full copy of the 1.x package, including its hand-authored files. For example, if that copy is in `TMP/RB_ST/hulls/mod/`, run

```powershell
python Instruments/RB_ST_Hulls/verify.py --mod TMP/RB_ST/hulls/mod
```

The verifier reparses the shipped scripts, compares hulls, sections and equipment eligibility with vanilla, and checks technologies, costs, weapon stats, upgrade paths, Colossus actions and localization references. Use `--mod` to verify another complete copy of the distribution. The player tests mid-campaign designer refresh, access to the edge slots, the mobile shipyard and ship limits. [Acceptance scenarios](../../docs/RB_ST/TZ_SOVIET_HULLS_EN.md#acceptance-checks)
