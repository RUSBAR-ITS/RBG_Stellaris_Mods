# UI Overhaul Dynamic - Fixes

## Contents

- [Aura fix](#aura-fix)
- [Installation and testing](#installation-and-testing)

## Aura fix

Version 0.0.2 targets Stellaris `v4.6.*`. An Instrument of Desire surge raises each eligible planet or arkship owned by the aura owner by one ascension tier up to the Ascension Slots limit. Each affected colony starts a ten-year cooldown. The aura owner receives the notification, including in systems where they have no starbase.

## Installation and testing

Load **UI Overhaul Dynamic - Fixes** after UI Overhaul Dynamic and UI Overhaul Dynamic - Ascension Slots. For manual installation, extract the `UIOD_FIXES` folder into the Stellaris user mod directory. Create a sibling `UIOD_FIXES.mod` file with the contents of `descriptor.mod` and the entry `path="mod/UIOD_FIXES"`. The fix works in every interface language. [Download 0.0.2](../../TMP/UIOD_FIXES/UIOD_FIXES_0.0.2.zip).

In game, set a limit above 10 and check a surge from tier 10 to 11 separately on a planet and an arkship. Check that the tier holds at the configured cap and during a second surge within ten years. [Specification](../../UIOD_RUS/Docs/TZ_SPLIT_EN.md) · [Changelog](CHANGELOG_EN.md) · [Game definitions](VANILLA_CHANGES_EN.md).
