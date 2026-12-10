# PIF changelog

## Contents

- [10 December 2026 — PIF 2.1.0 for Stellaris v4.6.2](#10-december-2026--pif-210-for-stellaris-v462)
- [10 December 2026 — PIF 2.0.2 candidate](#10-december-2026--pif-202-candidate)
- [10 December 2026 — PIF 2.0.1 candidate](#10-december-2026--pif-201-candidate)
- [7 December 2026 — PIF 2.0.0 for Stellaris v4.6.1](#7-december-2026--pif-200-for-stellaris-v461)
- [7 December 2026 — builder for Stellaris v4.6.1](#7-december-2026--builder-for-stellaris-v461)

## 10 December 2026 — PIF 2.1.0 for Stellaris v4.6.2

- Promoted the game files from candidate 2.0.2 to the `PIF/` distribution. During the playtest, Stellaris v4.6.2 (9281) loaded all 1,217 PIF definitions and generated a galaxy. Both `building_clone_vats` formula errors cleared.
- Updated the English and Russian Steam Workshop descriptions, the add-on author’s guide and the vanilla object inventory.

## 10 December 2026 — PIF 2.0.2 candidate

- Fixed the `building_clone_vats` loading error found during the playtest. The builder substitutes the file-local constant in the AI formula, preserving the vanilla weight of 150. The validator now flags an inaccessible variable in the hook file itself.
- Packaging accounts for the previous candidate issued for playtesting. The fix following the 2.0.1 playtest receives version 2.0.2.

## 10 December 2026 — PIF 2.0.1 candidate

- Rebuilt all five object categories for Stellaris `v4.6.2` (9281), including the volcanic gas extractors, the exotic gas specialization and its district. [Object inventory changes](AFFECTED_VANILLA_FILES_EN.md#additions-in-v462)
- The validator compared 1,217 objects from 66 source files with vanilla and checked 10,294 extension points and 18,684 variables. It reported no unclassified cases or discrepancies. The candidate was built separately for in-game testing.

## 7 December 2026 — PIF 2.0.0 for Stellaris v4.6.1

- The Steam description explains that changes to the build rules break backward compatibility with PIF 1.0.0.
- Replaced the five legacy layer specifications with a [v4.6.1 builder reference](../../Instruments/PIF_Build_Support/docs/PIF_TOOLS_REFERENCE_EN.md) linked to the active rules. Moved the object inventory and changelog to `docs/PIF/`.
- Updated the [Steam Workshop description](WORKSHOP_DESCRIPTION_EN.txt) and restored the original invitation to report bugs and compatibility problems. Added a [modder’s guide](README_EN.md) with examples of overriding the research lab’s settings and scripts.
- Updated the mod cover with a colony at dawn and five icons styled after the Stellaris planet interface. The Steam Workshop preview uses a 256-color PNG. At its original 1254 × 1254 resolution, the file is 831,119 bytes, below the launcher's 1 MiB limit.
- Promoted the tested build to the `PIF/` distribution directory. The mod version is `2.0.0`, with exact game compatibility set to `supported_version="v4.6.1"`.
- During the game run, the engine selected the PIF definitions for all 1,214 objects and reached galaxy generation. [Affected vanilla files and objects](AFFECTED_VANILLA_FILES_EN.md)

## 7 December 2026 — builder for Stellaris v4.6.1

- Selected the `2.0` series for PIF on Stellaris `v4.6.1`. Its first candidate is version `2.0.0`.
- Added configurable rules for repeated fields in one block. The builder sums numeric `*_add` contributions and retains the last numeric `mult` and the last job description flag. A mixed `mult` retains its script-value call. The validator independently derives expected values from vanilla, and the report counts the groups by rule.
- Added source-order numbering for independent settings in indistinguishable blocks. Each occurrence in the five affected pairs in Stellaris 4.6.1 now has its own variable. [Values by position](../../Instruments/PIF_Build_Support/docs/REPEATED_FIELDS_EN.md#results)
- Setting names include block names and configured vanilla references. The report distinguishes repeated fields within a block from collisions across separate blocks. The resort district has separate names for its base and special job contributions.
- Inspected the Windows 4.6.1 handlers for three kinds of repeated fields and added controls for independent in-game verification. [Repeated fields](../../Instruments/PIF_Build_Support/docs/REPEATED_FIELDS_EN.md)
- Added a five-layer PIF build using the existing Stellaris Parser. Builder configuration now defines sources, field placement, extension points and variable rules.
- Build reports include the vanilla object inventory and locations of unknown, ambiguous or conflicting definitions. Independent objects can be checked while decisions on the others are pending.
- Added independent vanilla equivalence and test add-on checks. Regression tests cover empty hooks, variable bindings, stable setting names, local constants and district display masks.
- Each run stores its artifacts and report separately under `TMP/PIF_Build_Support/`. [Run instructions](../../Instruments/PIF_Build_Support/docs/PIF_TOOLS_REFERENCE_EN.md#build-for-stellaris-v462)
