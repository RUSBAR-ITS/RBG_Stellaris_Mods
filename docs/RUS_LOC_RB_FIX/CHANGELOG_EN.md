# Russian Localization Fix RE RB — Changelog

## Contents

- [Version 0.0.4](#version-004)
- [Version 0.0.3](#version-003)
- [Version 0.0.2](#version-002)
- [Version 0.0.1](#version-001)
- [Specification draft](#specification-draft)

## Version 0.0.4

24 December 2026 · [Specification](../TZ_Personal_EN.md)

Removed the `unrest.4200.joiner_tooltip.nomadic` override. Russian Localization Fix RE 4.6.2 supplies the tooltip. The remaining 32 keys include `end_ella`. The `RUS_LOC_RB_FIX.mod` registration now points to the main `RUS_LOC_RB_FIX/` folder. The user checks the tooltip in game.

## Version 0.0.3

10 December 2026. Updated for Stellaris 4.6.2 and Russian Localization Fix RE 4.6.2.

- The black hole dive tooltip now says that the exodus destination has yet to be chosen. The revolt notification title identifies the subject empire as the entity that ceased to exist.
- Corrected the endings for “вышел / вышла / вышло / вышли” in revolt messages and “засёк / засекла / засекло / засекли” in the Cosmic Storms event.
- The stasis starport description uses the game's first-contact condition for the passage about ancestors. Its closing paragraph follows the 4.6.2 text.

The main build has 33 keys. The test copy has 32 so that RE supplies the nomadic revolt tooltip. Static checks covered eight verb forms, both starport branches and all 28 previous entries in the main build. Retirement of the RB nomadic tooltip override awaits in-game verification. [Specification and scenarios](TZ_0_0_3_EN.md)

## Version 0.0.2

7 December 2026. Raised the threshold for the `Ship name is too long` warning from 26 to 256 characters. The check counts the entire localised entry, including grammatical forms. All 9,217 names in the baseline log fit within the new limit. [Specification and in-game check](TZ_0_0_2_EN.md)

## Version 0.0.1

7 December 2026. Created the patch to load after Russian Localization Fix RE. The descriptor declares the base translation as a dependency and supports `v4.6.*`.

- Restored nine keys, including the tooltip that explains the breakaway world's subject status after a nomadic revolt.
- Translated sixteen entries containing English, including nanite interdictor section names, cryo pod clearance effects and both hive event variants.
- The economy tooltip uses the base translation’s genitive forms for workers, specialists and rulers. The [vanilla file inventory](VANILLA_CHANGES_EN.md) lists all affected keys.

The parser assembled 156,646 keys without the patch and 156,655 with it, with nine additions and nineteen replacements. Checks covered references, assembled sentences and the civilian living standards label. In-game tooltip rendering and a comparison of `error.log` and `setup.log` after a patched run are pending.

## Specification draft

10 December 2026. Drafted the [0.0.3 specification](TZ_0_0_3_EN.md) for Stellaris and Russian Localization Fix RE 4.6.2. It covers five corrections and the in-game check before retiring RB's nomadic revolt tooltip override.

7 December 2026. Drafted the [first release specification](TZ_0_0_1_EN.md) to restore 9 keys, translate 16 entries and fix three living standard labels.
