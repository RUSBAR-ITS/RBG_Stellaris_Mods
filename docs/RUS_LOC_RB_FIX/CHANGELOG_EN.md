# Russian Localization Fix RE RB — Changelog

## Contents

- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)
- [Specification draft](#specification-draft)

## Version 0.0.2

7 December 2026. Raised the threshold for the `Ship name is too long` warning from 26 to 256 characters. The check counts the entire localised entry, including grammatical forms. All 9,217 names in the baseline log fit within the new limit. [Specification and in-game check](TZ_0_0_2_EN.md)

## Version 0.0.1

7 December 2026. Created the patch to load after Russian Localization Fix RE. The descriptor declares the base translation as a dependency and supports `v4.6.*`.

- Restored nine keys, including the tooltip that explains the breakaway world's subject status after a nomadic revolt.
- Translated sixteen entries containing English, including nanite interdictor section names, cryo pod clearance effects and both hive event variants.
- The economy tooltip uses the base translation’s genitive forms for workers, specialists and rulers. The [vanilla file inventory](VANILLA_CHANGES_EN.md) lists all affected keys.

The parser assembled 156,646 keys without the patch and 156,655 with it, with nine additions and nineteen replacements. Checks covered references, assembled sentences and the civilian living standards label. In-game tooltip rendering and a comparison of `error.log` and `setup.log` after a patched run are pending.

## Specification draft

7 December 2026. Drafted the [first release specification](TZ_0_0_1_EN.md) to restore 9 keys, translate 16 entries and fix three living standard labels.
