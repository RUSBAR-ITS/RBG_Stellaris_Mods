# Russian Localization Fix RE RB — specification 0.0.2

## Contents

- [Warning threshold](#warning-threshold)
- [Verification](#verification)

## Warning threshold

In Stellaris 4.6.1 the ship name length check counts markup and grammatical forms supplied by Russian Localization Fix RE. It accounts for 9,217 warnings in the baseline log. The longest localised entry among those names contains 204 characters, and the longest displayed nominative form contains 26.

Set `NInterface.SHIP_NAME_SIZE_MAX = 256` in the mod's `unchecked_defines/rus_loc_rb_fix_interface.txt`. The threshold applies to all ship names, including those supplied by other translations and mods. Entries 27 through 256 characters long will no longer trigger this warning. The check still reports entries of 257 characters or more.

## Verification

1. Inspect uses of the setting in the installed game. Check the sizes of the name fields in the ship view, fleet list and rename dialog. The separate width setting `SHIP_NAME_CAP_LENGTH` has a vanilla value of 175.
2. Parse the override and check the threshold at 26, 27, 204, 256 and 257 characters. Match keys in the baseline log to the translation. Check the integrity of the 28 localisation entries from the previous release.
3. Restart the game with the same playset and compare the number of `Ship name is too long` entries in the new `error.log`. Check a Russian ship name in the ship view and fleet list, and again after manually renaming the ship.
