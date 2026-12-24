# PIF MZBS changelog

## Contents

- [2.1.1](#211)
- [2.1.0](#210)
- [2.0.1](#201)
- [2.0.0](#200)
- [1.0.0](#100)
- [0.1.1](#011)
- [0.1.0](#010)
- [Documentation update](#documentation-update)

## 2.1.1

24 December 2026 · [Specification](../TZ_Personal_EN.md)

Restored the 20 default files for 5/24/12/20 in the release. The full [personal copy](../../Personal/PIF_MZBS/README_PRESETS_EN.md) keeps 30/120/24/60. In the launcher, `PIF_MZBS_2_0_0_local.mod` points to the release with ID 3737495945 and `PIF_MZBS_custom.mod` points to the personal mod marked `(custom)` without an ID.

To restore the personal configuration from the release, copy `PIF_MZBS/` to `Personal/PIF_MZBS/`. Follow the [instructions](../../PIF_MZBS/README_PRESETS_EN.md#how-to-switch-presets) to apply `30_secondary_zones`, `120_buildings`, `024_buildings` and `060_buildings` from categories 01–04 respectively. Remove `remote_file_id` from the personal descriptor, append ` (custom)` to the name and mark the active profile in both guides.

## 2.1.0

- Added Fumarole Gas Capture to all five resource capacity presets for Stellaris `v4.6.2` and PIF 2.1.0. The presets cover 101 resource and specialized zones and 137 zones in total.
- Selected the release defaults of 5 secondary zones, 24 government buildings, 12 buildings per main secondary zone and 20 per resource zone.
- Restored the personal 30/120/24/60 presets for local play after publication. Fumarole Gas Capture also has capacity for 60 buildings.

## 2.0.1

- Selected 30 secondary zones, 120 government buildings, 24 buildings per main district secondary zone and 60 per resource or specialized zone for the local `RB_TEST` playset.
- Updated the Steam Workshop description with the current limits, preset selection instructions and existing-save behavior. [Workshop text](WORKSHOP_DESCRIPTION_EN.txt)
- The preset guide identifies the matching BPVR_CZRM 2.0.0 visual profiles, including the fifteen-row R060 option.
- Resource and specialized zones now support 4, 8, 20, 40 or 60 buildings per zone. The mod root uses the 20-building preset. The preset guide lists the four-slot row counts and the paths for switching presets.

## 2.0.0

- Migrated MZBS to Planetary Infrastructure Framework 2.0.0 for Stellaris `v4.6.1`.
- Updated the Workshop cover with holograms of planned districts and buildings along the colony's coast.
- Added the arkship urban district to all five secondary zone presets. The default now gives each of the 17 supported districts one government slot and five secondary slots.
- Added building limits for 9 urban arkship zones, 17 specialized arkship zones and both rural fortress zones. The building presets now cover 136 zones. The default limits are 24 for the government zone, 12 for main district secondary zones and 24 for resource and specialized zones.
- Updated the preset guides and added a list of affected vanilla files and objects. [Affected files and objects](AFFECTED_VANILLA_FILES_EN.md)

## 1.0.0

- Release

## 0.1.1

- Renamed capacity preset files to the `000_piz_*` prefix so scripted variable presets load before PIF defaults.
- Updated all active and preset capacity files to use the new `000_piz_*` filenames.
- Added troubleshooting notes for Stellaris cache issues when extra zone rows are visible but zone selection does not update.
- Added documentation for expected duplicate scripted variable warnings.
- Kept the repeated-slot expansion scheme unchanged.

## 0.1.0

- Initial PIF-compatible preset release.
- Added presets for secondary zone slots.
- Added presets for government, main-secondary, and resource/specialized zone building capacity.

## Documentation update

- Clarified that changing secondary zone count is strongly recommended for a new game.
- Documented safe rollback to PIF baseline by deleting `common/inline_scripts/pif/districts/` from this mod.
- Clarified that no vanilla secondary-zone preset is included because PIF already provides the baseline setup.
- Removed any recommendation to use third-party save-fixer tools.
